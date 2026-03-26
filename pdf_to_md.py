#!/usr/bin/env python3
"""
PDF to Markdown Converter

A tool to convert PDF files to Markdown format with:
- Text extraction from all pages
- Basic formatting preservation
- Table extraction (when possible)
- CLI interface
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

try:
    import pdfplumber
except ImportError:
    pdfplumber = None


def extract_text_pdfplumber(pdf_path: str) -> str:
    """Extract text from PDF using pdfplumber (preferred method)."""
    if pdfplumber is None:
        raise ImportError("pdfplumber is required. Install with: pip install pdfplumber")
    
    markdown_parts = []
    
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            # Extract text
            text = page.extract_text()
            if text:
                # Clean up whitespace
                text = clean_text(text)
                markdown_parts.append(f"## Page {i + 1}\n\n{text}")
            
            # Try to extract tables
            tables = page.extract_tables()
            for table in tables:
                if table:
                    md_table = format_table_as_markdown(table)
                    if markdown_parts:
                        markdown_parts[-1] += f"\n\n{md_table}\n"
    
    return "\n\n---\n\n".join(markdown_parts)


def extract_text_pypdf(pdf_path: str) -> str:
    """Extract text from PDF using PyPDF2 (fallback method)."""
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        raise ImportError("Either pdfplumber or PyPDF2 is required. Install with: pip install pdfplumber")
    
    reader = PdfReader(pdf_path)
    markdown_parts = []
    
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            text = clean_text(text)
            markdown_parts.append(f"## Page {i + 1}\n\n{text}")
    
    return "\n\n---\n\n".join(markdown_parts)


def clean_text(text: str) -> str:
    """Clean and normalize text for Markdown output."""
    # Remove excessive whitespace
    lines = text.split('\n')
    cleaned_lines = []
    
    for line in lines:
        # Strip leading/trailing whitespace
        line = line.strip()
        # Replace multiple spaces with single space
        line = ' '.join(line.split())
        if line or cleaned_lines:
            cleaned_lines.append(line)
    
    # Remove excessive blank lines
    result = []
    prev_empty = False
    for line in cleaned_lines:
        is_empty = not line
        if is_empty:
            if not prev_empty:
                result.append('')
            prev_empty = True
        else:
            result.append(line)
            prev_empty = False
    
    return '\n'.join(result).strip()


def format_table_as_markdown(table: list) -> str:
    """Format a table as Markdown."""
    if not table or not table[0]:
        return ""
    
    md_lines = []
    
    # Header row
    header = table[0]
    md_lines.append('| ' + ' | '.join(str(cell) if cell else '' for cell in header) + ' |')
    
    # Separator row
    md_lines.append('| ' + ' | '.join('---' for _ in header) + ' |')
    
    # Data rows
    for row in table[1:]:
        md_lines.append('| ' + ' | '.join(str(cell) if cell else '' for cell in row) + ' |')
    
    return '\n'.join(md_lines)


def convert_pdf_to_md(
    pdf_path: str,
    output_path: Optional[str] = None,
    method: str = "auto"
) -> str:
    """
    Convert a PDF file to Markdown format.
    
    Args:
        pdf_path: Path to the input PDF file
        output_path: Optional path for the output .md file
        method: Extraction method - "auto", "pdfplumber", or "pypdf"
    
    Returns:
        The markdown content as a string
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    if not pdf_path.suffix.lower() == '.pdf':
        raise ValueError(f"Not a PDF file: {pdf_path}")
    
    # Determine extraction method
    if method == "auto":
        if pdfplumber is not None:
            method = "pdfplumber"
        else:
            method = "pypdf"
    
    # Extract text
    if method == "pdfplumber":
        markdown = extract_text_pdfplumber(str(pdf_path))
    else:
        markdown = extract_text_pypdf(str(pdf_path))
    
    # Add title from filename
    title = pdf_path.stem.replace('_', ' ').replace('-', ' ')
    markdown = f"# {title}\n\n{markdown}"
    
    # Save to file if output path provided
    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(markdown, encoding='utf-8')
        print(f"Saved: {output_path}")
    
    return markdown


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Convert PDF files to Markdown format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s document.pdf                    # Convert and print to stdout
  %(prog)s document.pdf -o output.md       # Save to specific file
  %(prog)s document.pdf -o output/          # Save to directory with same name
  %(prog)s document.pdf --method pdfplumber # Force specific method
        """
    )
    
    parser.add_argument('pdf', help="Path to the PDF file")
    parser.add_argument('-o', '--output', help="Output .md file or directory")
    parser.add_argument(
        '--method',
        choices=['auto', 'pdfplumber', 'pypdf'],
        default='auto',
        help="Text extraction method (default: auto)"
    )
    parser.add_argument('-p', '--print', action='store_true', help="Print output to stdout")
    
    args = parser.parse_args()
    
    try:
        # Determine output path
        output_path = None
        if args.output:
            output_path = args.output
            # If it's a directory, use the PDF filename with .md extension
            if Path(output_path).is_dir():
                pdf_name = Path(args.pdf).stem
                output_path = str(Path(output_path) / f"{pdf_name}.md")
        
        # Convert
        markdown = convert_pdf_to_md(
            args.pdf,
            output_path=output_path,
            method=args.method
        )
        
        # Print if requested or no output file
        if args.print or not output_path:
            print(markdown)
        
        return 0
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
