# 🚀 Project Task - Multi-Project Portfolio

A comprehensive collection of three powerful web applications built with Python, showcasing different domains of software development: AI-powered code analysis, financial management, and document processing.

## 📋 Projects Overview

### 1. 🔍 AI Code Reviewer
An intelligent multi-language code analysis tool that automatically reviews and improves code quality across multiple programming languages using industry-standard tools.

**Key Features:**
- Multi-language support (Python, JavaScript, CSS, HTML, Java, C++)
- Automated analysis with specialized tools for each language
- Interactive Streamlit UI with real-time feedback
- File upload and code pasting capabilities
- Comprehensive reports with improvement suggestions
- Export functionality for detailed analysis reports

![AI Code Reviewer Demo](ai_code_reviewer/demo.gif)

### 2. 💰 Personal Expense & Income Tracker
A comprehensive web-based financial management application for tracking expenses and income with interactive visualizations and budget management.

**Key Features:**
- User authentication with secure SQLite database
- Expense and income tracking with detailed categorization
- Interactive dashboards with multiple chart types
- Real-time budget alerts and spending limits
- Data filtering, export to Excel/CSV, and CSV import
- Comprehensive financial reports and analytics

![Expense Tracker Demo](expense_tracker/demo.gif)

### 3. 📖 PDF to Audiobook Converter
A web application that converts PDF documents into spoken audio files using text-to-speech technology with a modern, responsive interface.

**Key Features:**
- PDF text extraction and cleaning
- Text-to-speech conversion with MP3 output
- Web-based interface with real-time feedback
- Volume and speed controls for audio customization
- File upload/download functionality
- Bootstrap-based responsive design

![Audiobook Converter Demo](audiobook/audio_demo.gif)

## 🛠️ Technologies Used

### Core Technologies
- **Python 3.8+** - Primary programming language
- **Streamlit** - Web application framework for AI Code Reviewer and Expense Tracker
- **Flask** - Web framework for Audiobook Converter
- **SQLite** - Database management

### Data Processing & Analysis
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Plotly** - Interactive data visualizations
- **PyMuPDF** - PDF text extraction
- **OpenPyXL** - Excel file handling

### AI & Code Analysis
- **Flake8, Black, Radon** - Python code analysis
- **ESLint, Prettier** - JavaScript analysis
- **Stylelint** - CSS analysis
- **HTMLHint** - HTML validation
- **Checkstyle, PMD, SpotBugs** - Java analysis
- **clang-tidy, cppcheck** - C++ analysis

### Audio Processing
- **pyttsx3** - Text-to-speech conversion
- **Werkzeug** - File handling utilities

### Web Technologies
- **Bootstrap** - Responsive design framework
- **Jinja2** - Template engine
- **HTML/CSS/JavaScript** - Frontend development

## 📦 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git (for cloning repositories)

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd project-task
   ```

2. **Set up each project:**

   **AI Code Reviewer:**
   ```bash
   cd ai_code_reviewer
   pip install -r requirements.txt
   python install_tools.py  # Installs external analysis tools
   ```

   **Expense Tracker:**
   ```bash
   cd ../expense_tracker
   pip install -r requirements.txt
   ```

   **Audiobook Converter:**
   ```bash
   cd ../audiobook
   pip install -r requirements.txt
   ```

## 🚀 Running the Applications

### AI Code Reviewer
```bash
cd ai_code_reviewer
streamlit run app.py
```
Access at: `http://localhost:8501`

### Expense Tracker
```bash
cd expense_tracker
streamlit run expense_tracker.py
```
Access at: `http://localhost:8501`

### Audiobook Converter
```bash
cd audiobook
python app.py
```
Access at: `http://localhost:5000`

## 📁 Project Structure

```
project-task/
├── ai_code_reviewer/           # AI-powered code analysis tool
│   ├── app.py                 # Main Streamlit application
│   ├── analysis_*.py          # Language-specific analyzers
│   ├── language_utils.py      # Language detection utilities
│   ├── install_tools.py       # Tool installation script
│   ├── requirements.txt       # Python dependencies
│   ├── demo.gif              # Demo animation
│   └── testing/              # Sample code files for testing
│       ├── python.py
│       ├── javascript.js
│       ├── java.java
│       ├── cpp.cpp
│       ├── html.html
│       └── css.css
├── expense_tracker/           # Financial management application
│   ├── expense_tracker.py     # Main Streamlit application
│   ├── requirements.txt       # Python dependencies
│   ├── demo.gif              # Demo animation
│   ├── user_data.db          # SQLite database (auto-created)
│   └── README.md             # Detailed documentation
├── audiobook/                 # PDF to audio converter
│   ├── app.py                # Flask application
│   ├── requirements.txt      # Python dependencies
│   ├── audio_demo.gif        # Demo animation
│   ├── sample.pdf            # Test PDF file
│   ├── templates/            # HTML templates
│   │   └── index.html
│   ├── static/               # CSS and JS files
│   │   ├── css/
│   │   └── js/
│   ├── uploads/              # Uploaded files directory
│   └── audio_output/         # Generated audio files
├── README.md                 # This overview file
└── LICENSE                   # Project license
```

## 🎯 Key Features by Project

### AI Code Reviewer
- ✅ Multi-language code analysis
- ✅ Industry-standard tool integration
- ✅ Real-time analysis and feedback
- ✅ Comprehensive reporting system
- ✅ File upload and code pasting
- ✅ Export functionality

### Expense Tracker
- ✅ User authentication system
- ✅ Dual expense/income tracking
- ✅ Interactive data visualizations
- ✅ Budget management with alerts
- ✅ Data import/export capabilities
- ✅ Comprehensive financial reports

### Audiobook Converter
- ✅ PDF text extraction
- ✅ Text-to-speech conversion
- ✅ Audio customization controls
- ✅ Web-based file management
- ✅ Responsive modern UI
- ✅ Real-time processing feedback

## 🔧 Development & Testing

### Testing Files
- **AI Code Reviewer**: Sample code files in `testing/` directory for each supported language
- **Expense Tracker**: Built-in sample data loading functionality
- **Audiobook Converter**: `sample.pdf` for testing PDF conversion

### Development Setup
Each project can be developed independently with its own virtual environment:
```bash
# For each project
cd <project_name>
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 📊 Project Metrics

| Project | Languages | Key Technologies | Complexity |
|---------|-----------|------------------|------------|
| AI Code Reviewer | 6 languages | Streamlit, Multiple analyzers | High |
| Expense Tracker | Python | Streamlit, Pandas, Plotly | Medium |
| Audiobook Converter | Python | Flask, PyMuPDF, pyttsx3 | Medium |

## 🤝 Contributing

1. Choose a project to contribute to
2. Fork the repository
3. Create a feature branch
4. Make your changes
5. Test thoroughly
6. Submit a pull request

## 📄 License

This project collection is open source and available under the [MIT License](LICENSE).

## 📞 Support

For questions or issues related to specific projects:
- **AI Code Reviewer**: Check the `ai_code_reviewer/README.md`
- **Expense Tracker**: Check the `expense_tracker/README.md`
- **Audiobook Converter**: Check the `audiobook/README.md`

## 🎉 Getting Started

1. Choose a project that interests you
2. Follow the installation instructions above
3. Run the application and explore its features
4. Use the demo GIFs as reference for expected functionality
5. Experiment with the sample files provided

Each project demonstrates different aspects of Python development and can serve as a foundation for further customization and enhancement.
