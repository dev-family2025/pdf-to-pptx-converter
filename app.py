import os
import uuid
from flask import Flask, render_template, request, send_from_directory, jsonify
from werkzeug.utils import secure_filename
from converter import PDFConverter

app = Flask(__name__)

# Configurations
UPLOAD_FOLDER = 'uploads'
DOWNLOAD_FOLDER = 'downloads'
ALLOWED_EXTENSIONS = {'pdf'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['DOWNLOAD_FOLDER'] = DOWNLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024 * 1024  # 32MB limit

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        unique_id = str(uuid.uuid4())
        pdf_filename = f"{unique_id}_{filename}"
        pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], pdf_filename)
        
        file.save(pdf_path)
        
        pptx_filename = f"{unique_id}_{filename.rsplit('.', 1)[0]}.pptx"
        pptx_path = os.path.join(app.config['DOWNLOAD_FOLDER'], pptx_filename)
        
        try:
            converter = PDFConverter(dpi=300)
            converter.convert_to_pptx(pdf_path, pptx_path)
            
            # Clean up the original PDF
            # os.remove(pdf_path) # We can keep it or remove it. Better remove for space.
            
            return jsonify({
                'success': True,
                'download_url': f'/download/{pptx_filename}',
                'filename': pptx_filename
            })
        except Exception as e:
            if os.path.exists(pdf_path):
                os.remove(pdf_path)
            return jsonify({'error': str(e)}), 500
    
    return jsonify({'error': 'File type not allowed'}), 400

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(app.config['DOWNLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)
