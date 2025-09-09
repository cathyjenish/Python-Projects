import subprocess
from typing import Dict, Any
from analysis_base import BaseAnalyzer

class CSSAnalyzer(BaseAnalyzer):
    """Enhanced Analyzer for CSS code with Stylelint and Prettier."""

    def __init__(self, filename: str):
        super().__init__('css')
        self.filename = filename

    def analyze_with_stylelint(self, file_path: str) -> str:
        """Run Stylelint analysis on the code."""
        result = self.run_command(['stylelint', file_path])
        return result['stdout'].strip() if result['stdout'] else "✅ No Stylelint issues found"

    def format_code(self, code: str) -> str:
        """Format CSS code using Prettier and return formatted code."""
        temp_file_path = self.create_temp_file(code, '.css')
        try:
            # Use Prettier with --stdin-filepath to get formatted code via stdout
            result = self.run_command(['prettier', '--stdin-filepath', temp_file_path], input_text=code)

            if result['success'] and result['stdout']:
                return result['stdout']
            # fallback to original code
            return code
        finally:
            self.cleanup()

    def analyze(self, code: str, filename: str) -> Dict[str, Any]:
        """Comprehensive CSS code analysis with formatting."""
        temp_file_path = self.create_temp_file(code, '.css')

        try:
            # Run Stylelint analysis
            stylelint_output = self.analyze_with_stylelint(temp_file_path)

            # Always try to format with Prettier
            formatted_code = self.format_code(code)

            return {
                'stylelint': stylelint_output,
                'formatted_code': formatted_code,
                'original_code': code,
                'language': 'css'
            }
        finally:
            self.cleanup()
