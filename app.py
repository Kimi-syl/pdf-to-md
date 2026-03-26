"""
PDF to Markdown Web Converter

A Flask web application for converting PDF files to Markdown format.
"""

import os
import tempfile
from flask import Flask, request, render_template, send_file, jsonify
from pdf_to_md import convert_pdf_to_md

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = tempfile.mkdtemp()

ALLOWED_EXTENSIONS = {'pdf'}


def allowed_file(filename):
    """Check if the file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/convert', methods=['POST'])
def convert():
    """Handle PDF upload and conversion."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Please upload a PDF.'}), 400
    
    try:
        # Save uploaded file
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Convert to markdown
        markdown = convert_pdf_to_md(filepath)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'markdown': markdown,
            'filename': filename.rsplit('.', 1)[0] + '.md'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/download', methods=['POST'])
def download():
    """Download the converted markdown file."""
    data = request.get_json()
    
    if 'markdown' not in data:
        return jsonify({'error': 'No markdown content provided'}), 400
    
    # Create a temporary file
    temp = tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False)
    temp.write(data['markdown'])
    temp.close()
    
    return send_file(
        temp.name,
        mimetype='text/markdown',
        as_attachment=True,
        download_name=data.get('filename', 'converted.md')
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
