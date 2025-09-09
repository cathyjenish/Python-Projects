import subprocess
import sys
from typing import Dict, Any, Optional
from analysis_base import BaseAnalyzer

class PythonAnalyzer(BaseAnalyzer):
    """Analyzer for Python code."""
    
    def __init__(self, filename: str):
        super().__init__('python')
        self.filename = filename
    
    def analyze_with_flake8(self, file_path: str) -> str:
        """Run flake8 analysis on the code."""
        result = self.run_command([sys.executable, '-m', 'flake8', '--format', 'default', file_path])
        return result['stdout'] if result['stdout'] else "No flake8 issues found"
    
    def analyze_with_black(self, file_path: str) -> str:
        """Run black formatting check on the code."""
        result = self.run_command([sys.executable, '-m', 'black', '--check', '--diff', file_path])
        return result['stdout'] if result['stdout'] else "No formatting issues found"
    
    def analyze_with_radon(self, file_path: str) -> str:
        """Run radon complexity analysis on the code."""
        result = self.run_command([sys.executable, '-m', 'radon', 'cc', '-a', file_path])
        return result['stdout'] if result['stdout'] else "No complexity issues found"
    
    def format_code(self, code: str, filename: str) -> Optional[str]:
        """Format code using black and return the formatted code."""
        temp_file_path = self.create_temp_file(code, '.py')
        try:
            result = self.run_command([sys.executable, '-m', 'black', '--quiet', temp_file_path])
            if result['success']:
                with open(temp_file_path, 'r') as f:
                    return f.read()
            return None
        finally:
            self.cleanup()
    
    def analyze(self, code: str, filename: str) -> Dict[str, Any]:
        """Comprehensive Python code analysis."""
        temp_file_path = self.create_temp_file(code, '.py')
        
        try:
            # Run all analyses
            flake8_output = self.analyze_with_flake8(temp_file_path)
            black_output = self.analyze_with_black(temp_file_path)
            radon_output = self.analyze_with_radon(temp_file_path)
            
            # Format the code with black
            formatted_code = self.format_code(code, filename)
            
            return {
                'flake8': flake8_output,
                'black': black_output,
                'radon': radon_output,
                'formatted_code': formatted_code,
                'original_code': code,
                'language': 'python'
            }
        finally:
            self.cleanup()
