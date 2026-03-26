"""
PDF to Markdown Web Converter - Replit Version
"""

import os
from flask import Flask, request, render_template, send_file, jsonify
from pdf_to_md import convert_pdf_to_md

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

ALLOWED_EXTENSIONS = {'pdf'}

# Ensure upload directory exists
UPLOAD_FOLDER = '/tmp/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/convert', methods=['POST'])
def convert():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Please upload a PDF.'}), 400
    
    try:
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Convert to markdown
        markdown = convert_pdf_to_md(filepath)
        
        # Clean up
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
    import tempfile
    data = request.get_json()
    
    if 'markdown' not in data:
        return jsonify({'error': 'No markdown content'}), 400
    
    temp = tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False)
    temp.write(data['markdown'])
    temp.close()
    
    return send_file(
        temp.name,
        mimetype='text/markdown',
        as_attachment=True,
        download_name=data.get('filename', 'converted.md')
    )


if __name__ == "__main__":
    # Get port from environment (Replit sets this)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)