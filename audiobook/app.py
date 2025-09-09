from flask import Flask, render_template, request, jsonify, send_file
import fitz  # PyMuPDF
import pyttsx3
import os
import threading

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['AUDIO_FOLDER'] = 'audio_output'

# Create directories if they don't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['AUDIO_FOLDER'], exist_ok=True)

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF file"""
    try:
        pdf_document = fitz.open(pdf_path)
        text = ""
        for page in pdf_document:
            page_text = page.get_text()
            if page_text.strip():
                text += page_text + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")

def clean_text(text):
    """Clean and format extracted text"""
    # Remove extra whitespace and newlines
    lines = text.split('\n')
    cleaned_lines = [line.strip() for line in lines if line.strip()]
    return ' '.join(cleaned_lines)

def convert_text_to_speech(text, output_path, volume=0.5, speed=200):
    """Convert text to speech and save as MP3"""
    try:
        engine = pyttsx3.init()
        engine.setProperty('volume', volume)
        engine.setProperty('rate', speed)
        engine.save_to_file(text, output_path)
        engine.runAndWait()
        return True
    except Exception as e:
        raise Exception(f"Error converting text to speech: {str(e)}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and file.filename.lower().endswith('.pdf'):
            # Save uploaded file
            filename = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filename)
            
            # Extract text from PDF
            text = extract_text_from_pdf(filename)
            cleaned_text = clean_text(text)
            
            if not cleaned_text:
                return jsonify({'error': 'No text found in PDF'}), 400
            
            return jsonify({
                'success': True,
                'filename': file.filename,
                'text_preview': cleaned_text[:500] + '...' if len(cleaned_text) > 500 else cleaned_text,
                'text_length': len(cleaned_text)
            })
        else:
            return jsonify({'error': 'Invalid file format. Please upload a PDF file.'}), 400
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/convert', methods=['POST'])
def convert_to_audio():
    try:
        data = request.json
        filename = data.get('filename')
        volume = float(data.get('volume', 0.5))
        speed = int(data.get('speed', 200))
        
        if not filename:
            return jsonify({'error': 'Filename not provided'}), 400
        
        pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        audio_filename = f"{os.path.splitext(filename)[0]}.mp3"
        audio_path = os.path.join(app.config['AUDIO_FOLDER'], audio_filename)
        
        # Extract and convert text
        text = extract_text_from_pdf(pdf_path)
        cleaned_text = clean_text(text)
        
        # Convert to speech in a separate thread
        def conversion_task():
            convert_text_to_speech(cleaned_text, audio_path, volume, speed)
        
        thread = threading.Thread(target=conversion_task)
        thread.start()
        thread.join()  # Wait for conversion to complete
        
        return jsonify({
            'success': True,
            'audio_file': audio_filename,
            'message': 'Conversion completed successfully'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_audio(filename):
    try:
        audio_path = os.path.join(app.config['AUDIO_FOLDER'], filename)
        if os.path.exists(audio_path):
            return send_file(audio_path, as_attachment=True)
        else:
            return jsonify({'error': 'Audio file not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/audio/<filename>')
def get_audio(filename):
    try:
        audio_path = os.path.join(app.config['AUDIO_FOLDER'], filename)
        if os.path.exists(audio_path):
            return send_file(audio_path)
        else:
            return jsonify({'error': 'Audio file not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
