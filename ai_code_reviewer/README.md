# 🔍 AI Code Reviewer

An intelligent multi-language code analysis tool built with Streamlit that automatically reviews and improves code quality across multiple programming languages using industry-standard tools.

## ✨ Features

- **Multi-Language Support**: Analyze code in Python, JavaScript, CSS, HTML, Java, and C++
- **Automated Analysis**: Uses specialized tools for each language to detect issues and provide improvements
- **Interactive UI**: Clean Streamlit interface for easy code input and analysis
- **File Upload**: Support for uploading code files directly
- **Comprehensive Reports**: Detailed analysis with improvement suggestions
- **Export Functionality**: Download complete analysis reports
- **Real-time Feedback**: Instant results with metrics and suggestions

## 🎥 Demo

![AI Code Reviewer Demo](demo.gif)

*Watch the tool in action analyzing code across multiple languages and providing detailed feedback.*

## 🛠️ Supported Languages & Tools

### Python
- **Flake8**: Style guide enforcement (PEP 8 compliance)
- **Black**: Code formatter
- **Radon**: Complexity analyzer

### JavaScript
- **ESLint**: Linting and code quality
- **Prettier**: Code formatter

### CSS
- **Stylelint**: CSS linter

### HTML
- **HTMLHint**: HTML validator and linter

### Java
- **Checkstyle**: Coding standard checker
- **PMD**: Source code analyzer
- **SpotBugs**: Bug pattern detector
- **Google Java Format**: Code formatter

### C++
- **clang-tidy**: Static analyzer
- **cppcheck**: Static analysis tool
- **clang-format**: Code formatter

## 📦 Installation

1. Clone or navigate to the project directory:
```bash
cd ai_code_reviewer
```

2. Install the required dependencies using the installation script:
```bash
python install_tools.py
```

Or manually install using pip:
```bash
pip install -r requirements.txt
```

**Note**: The installation script will also install the necessary external tools (ESLint, clang-tidy, etc.) for multi-language support.

## 🚀 Usage

1. Run the Streamlit application:
```bash
streamlit run app.py
```

2. Open your web browser and navigate to the local URL (typically `http://localhost:8501`)

3. Choose your input method:
   - **Upload a file**: Use the file uploader to select a code file (.py, .js, .css, .html, .java, .cpp)
   - **Paste code**: Enter code directly in the text area and select the language from the dropdown

4. Click the "🚀 Analyze Code" button to start the analysis

5. Review the results including:
   - Language-specific issue counts
   - Detailed analysis from each tool
   - Formatted code output (when applicable)
   - Improvement suggestions

6. Download a comprehensive report for future reference

## 📊 Analysis Output

The tool generates detailed reports that include:
- **Summary Metrics**: Issue counts and status for each analysis tool
- **Detailed Analysis**: Raw output from each language-specific tool
- **Improvement Suggestions**: Actionable recommendations for code quality
- **Formatted Code**: Automatically formatted version (when supported)
- **Export Reports**: Downloadable text reports with complete analysis

## 🧪 Sample Code

The `testing/` directory contains sample code files for each supported language:
- `python.py` - Python code with style and complexity issues
- `javascript.js` - JavaScript code for linting
- `css.css` - CSS code for style checking
- `html.html` - HTML code for validation
- `java.java` - Java code for static analysis
- `cpp.cpp` - C++ code for analysis

Use these files to test the analyzer and understand the types of issues it can detect.


