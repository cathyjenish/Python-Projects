import os
import subprocess
import sys
import tempfile
from typing import Dict, Any, Optional
from pathlib import Path

class BaseAnalyzer:
    """Base class for all language analyzers."""
    
    def __init__(self, language: str):
        self.language = language
        self.temp_file_path = None
    
    def create_temp_file(self, code: str, extension: str) -> str:
        """Create a temporary file with the given code and extension."""
        with tempfile.NamedTemporaryFile(delete=False, suffix=extension, mode='w', encoding='utf-8') as temp_file:
            temp_file.write(code)
            self.temp_file_path = temp_file.name
        return self.temp_file_path
    
    def cleanup(self):
        """Clean up temporary files."""
        if self.temp_file_path and os.path.exists(self.temp_file_path):
            os.remove(self.temp_file_path)
    
    def run_command(self, command: list, capture_output: bool = True) -> Dict[str, Any]:
        """Run a command and return the result."""
        try:
            result = subprocess.run(
                command,
                capture_output=capture_output,
                text=True,
                encoding='utf-8',
                errors='replace'
            )
            return {
                'success': result.returncode == 0,
                'stdout': result.stdout,
                'stderr': result.stderr,
                'returncode': result.returncode
            }
        except FileNotFoundError:
            return {
                'success': False,
                'stdout': '',
                'stderr': f"Command not found: {command[0]}",
                'returncode': 127
            }
        except Exception as e:
            return {
                'success': False,
                'stdout': '',
                'stderr': f"Error running command: {str(e)}",
                'returncode': 1
            }
    
    def analyze(self, code: str, filename: str) -> Dict[str, Any]:
        """Analyze code - to be implemented by subclasses."""
        raise NotImplementedError("Subclasses must implement analyze method")
    
    def format_code(self, code: str, filename: str) -> Optional[str]:
        """Format code - to be implemented by subclasses."""
        raise NotImplementedError("Subclasses must implement format_code method")

def get_analyzer(language: str, filename: str):
    """Factory function to get the appropriate analyzer for the language."""
    from analysis_python import PythonAnalyzer
    from analysis_javascript import JavaScriptAnalyzer
    from analysis_css import CSSAnalyzer
    from analysis_html import HTMLAnalyzer
    from analysis_java import JavaAnalyzer
    from analysis_cpp import CppAnalyzer
    
    analyzers = {
        'python': PythonAnalyzer,
        'javascript': JavaScriptAnalyzer,
        'css': CSSAnalyzer,
        'html': HTMLAnalyzer,
        'java': JavaAnalyzer,
        'cpp': CppAnalyzer
    }
    
    analyzer_class = analyzers.get(language)
    if analyzer_class:
        return analyzer_class(filename)
    else:
        raise ValueError(f"No analyzer available for language: {language}")
