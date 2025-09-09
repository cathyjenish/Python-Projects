# PDF to Audiobook Converter

## Objective
This web application converts PDF content into spoken audio using PyMuPDF, pyttsx3, and Flask with a modern frontend interface.

## 🎥 Demo

![ PDF to Audiobook Converter Demo](audio_demo.gif)

## Features
- Load and extract text from PDF files
- Clean extracted text and handle empty pages
- Convert text to speech and save as MP3
- Web-based user interface with real-time feedback
- Volume and speed controls for audio customization
- File upload and download functionality

## Requirements
- Python 3.x
- PyMuPDF
- pyttsx3
- Flask
- Werkzeug
- Jinja2

## Installation
1. Navigate to the `audiobook` directory
2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the Flask application:
   ```bash
   python app.py
   ```
2. Open your web browser and go to `http://localhost:5000`
3. Upload a PDF file using the file upload interface
4. Adjust volume and speed settings as desired
5. Click "Convert to Audiobook" to generate the audio file
6. Download the generated MP3 file

## Web Application Features
- **Modern UI**: Bootstrap-based responsive design
- **Real-time Feedback**: Loading indicators and error messages
- **Audio Controls**: Adjustable volume and speech speed
- **File Management**: Automatic file upload and download handling
- **Error Handling**: Comprehensive error messages and validation

## Sample PDF
A sample PDF file is included for testing purposes.

## Project Structure
```
audiobook/
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Main HTML template
├── static/
│   ├── css/
│   │   └── styles.css # Custom styles
│   └── js/
│       └── app.js     # Frontend JavaScript
├── uploads/           # Uploaded PDF files
├── audio_output/      # Generated audio files
└── sample.pdf         # Test PDF file
```


