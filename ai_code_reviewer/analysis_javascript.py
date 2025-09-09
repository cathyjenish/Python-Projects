import subprocess
import os
from typing import Dict, Any, Optional
from analysis_base import BaseAnalyzer


class JavaScriptAnalyzer(BaseAnalyzer):
    """Analyzer for JavaScript code using ESLint, Prettier, and optionally JSHint."""

    def __init__(self, filename: str):
        super().__init__('javascript')
        self.filename = filename

    def analyze_with_eslint(self, file_path: str) -> str:
        """Run ESLint analysis on the code."""
        result = self.run_command(['eslint', '--format', 'stylish', file_path])
        if result['success'] and result['stdout']:
            return result['stdout']
        return result['stderr'] if result['stderr'] else "No ESLint issues found"

    def analyze_with_jshint(self, file_path: str) -> str:
        """Run JSHint analysis on the code."""
        result = self.run_command(['jshint', file_path])
        if result['success'] and result['stdout']:
            return result['stdout']
        return result['stderr'] if result['stderr'] else "No JSHint issues found"

    def format_code(self, code: str, filename: str) -> Optional[str]:
        """Format JavaScript code using Prettier and return the formatted code."""
        temp_file_path = self.create_temp_file(code, '.js')
        try:
            result = self.run_command(['prettier', '--write', temp_file_path])
            if result['success']:
                with open(temp_file_path, 'r', encoding='utf-8') as f:
                    return f.read()
            return None
        finally:
            self.cleanup()

    def analyze(self, code: str, filename: str) -> Dict[str, Any]:
        """Comprehensive JavaScript code analysis with ESLint, JSHint, and Prettier."""
        temp_file_path = self.create_temp_file(code, '.js')

        try:
            # Run analyses
            eslint_output = self.analyze_with_eslint(temp_file_path)
            jshint_output = self.analyze_with_jshint(temp_file_path)

            # Format the code with Prettier
            formatted_code = self.format_code(code, filename)

            return {
                'eslint': eslint_output,
                'jshint': jshint_output,
                'formatted_code': formatted_code,
                'original_code': code,
                'language': 'javascript',
                'filename': filename,
                'status': 'success'
            }
        except Exception as e:
            return {
                'error': str(e),
                'language': 'javascript',
                'filename': filename,
                'status': 'failed'
            }
        finally:
            self.cleanup()
