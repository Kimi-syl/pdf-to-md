# PDF to Markdown Converter

A simple web application that converts PDF files to Markdown format.

## Features

- Upload PDF files via drag & drop or file picker
- Extract text from all pages
- Convert tables to Markdown format
- Copy to clipboard or download as .md file
- Clean, modern UI

## Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/pdf-to-md.git
cd pdf-to-md

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Run the web application
python app.py
```

Open your browser and navigate to `http://localhost:5000`

## CLI Usage

You can also use the command-line interface:

```bash
# Convert and print to stdout
python pdf_to_md.py document.pdf

# Save to specific file
python pdf_to_md.py document.pdf -o output.md

# Save to directory
python pdf_to_md.py document.pdf -o output_folder/
```

## Project Structure

```
pdf-to-md/
├── app.py              # Flask web application
├── pdf_to_md.py        # Core conversion logic
├── templates/
│   └── index.html      # Frontend HTML template
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## Tech Stack

- **Backend**: Python, Flask, pdfplumber, PyPDF2
- **Frontend**: HTML, Tailwind CSS, Vanilla JavaScript

## License

MIT License
