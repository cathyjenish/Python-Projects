import subprocess
from typing import Dict, Any, Optional
from analysis_base import BaseAnalyzer

class HTMLAnalyzer(BaseAnalyzer):
    """Analyzer for HTML code."""
    
    def __init__(self, filename: str):
        super().__init__('html')
        self.filename = filename
    
    def analyze_with_htmlhint(self, file_path: str) -> str:
        try:
            result = self.run_command(['htmlhint', file_path])
            return result['stdout'] if result['stdout'] else "No HTMLHint issues found"
        except FileNotFoundError:
            return "HTMLHint is not installed or not found in PATH"

    
    def format_code(self, code: str, filename: str) -> Optional[str]:
        """Format HTML code using Prettier and return the formatted code."""
        temp_file_path = self.create_temp_file(code, '.html')
        try:
            result = self.run_command(['prettier', '--write', temp_file_path])
            if result['success']:
                with open(temp_file_path, 'r') as f:
                    return f.read()
            return None
        finally:
            self.cleanup()
    
    def analyze(self, code: str, filename: str) -> Dict[str, Any]:
        """Comprehensive HTML code analysis."""
        temp_file_path = self.create_temp_file(code, '.html')
        
        try:
            # Run HTMLHint analysis
            htmlhint_output = self.analyze_with_htmlhint(temp_file_path)
            
            # Format the code with Prettier
            formatted_code = self.format_code(code, filename)
            
            return {
                'success': True,
                'htmlhint': htmlhint_output,
                'formatted_code': formatted_code,
                'original_code': code,
                'language': 'html'
            }
        finally:
            self.cleanup()
