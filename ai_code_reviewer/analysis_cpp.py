import re
from typing import Dict, Any
from analysis_base import BaseAnalyzer

class CppAnalyzer(BaseAnalyzer):
    """Enhanced Analyzer for C++ code with formatting and custom style review."""

    def __init__(self, filename: str):
        super().__init__('cpp')
        self.filename = filename

    def analyze_with_clang_tidy(self, file_path: str) -> str:
        """Run clang-tidy analysis on the code."""
        result = self.run_command(['clang-tidy', file_path, '--'])
        return result['stdout'].strip() if result['stdout'] else "✅ No clang-tidy issues found"

    def analyze_with_cppcheck(self, file_path: str) -> str:
        """Run cppcheck analysis on the code."""
        result = self.run_command(['cppcheck', '--enable=all', '--quiet', file_path])
        return result['stdout'].strip() if result['stdout'] else "✅ No cppcheck issues found"

    def format_code(self, code: str) -> str:
        """Format C++ code using clang-format and return the formatted code."""
        temp_file_path = self.create_temp_file(code, '.cpp')
        try:
            result = self.run_command(['clang-format', temp_file_path])
            if result['success'] and result['stdout']:
                return result['stdout']
            return code
        finally:
            self.cleanup()

    def analyze_style_issues(self, code: str) -> Dict[str, Any]:
        """Custom style checks: spacing, indentation, namespace usage."""
        issues = []

        lines = code.split("\n")
        for i, line in enumerate(lines, start=1):
            # Check for no spacing around operators (basic regex for + - * / =)
            if re.search(r"\w[+\-*/=]\w", line):
                issues.append(f"Line {i}: No spacing around operator → `{line.strip()}`")

            # Check for poor indentation (tab instead of 4 spaces, or mix)
            if "\t" in line:
                issues.append(f"Line {i}: Uses tab indentation, prefer spaces → `{line.strip()}`")
            elif re.match(r"^ +", line):
                spaces = len(re.match(r"^ +", line).group(0))
                if spaces % 4 != 0:  # assume 4-space indent
                    issues.append(f"Line {i}: Indentation not multiple of 4 spaces → `{line.strip()}`")

            # Check for using namespace std
            if "using namespace std;" in line:
                issues.append(f"Line {i}: Avoid `using namespace std;` → `{line.strip()}`")

        return {
            "style_issues": issues if issues else ["✅ No custom style issues found"]
        }

    def analyze(self, code: str, filename: str) -> Dict[str, Any]:
        """Comprehensive C++ code analysis with formatting and style checks."""
        temp_file_path = self.create_temp_file(code, '.cpp')
        try:
            # Static analysis tools
            clang_tidy_output = self.analyze_with_clang_tidy(temp_file_path)
            cppcheck_output = self.analyze_with_cppcheck(temp_file_path)

            # Code formatting
            formatted_code = self.format_code(code)

            # Custom style review
            style_results = self.analyze_style_issues(code)

            return {
                'clang_tidy': clang_tidy_output,
                'cppcheck': cppcheck_output,
                'formatted_code': formatted_code,
                'original_code': code,
                'language': 'cpp',
                'custom_style_issues': style_results["style_issues"]
            }
        finally:
            self.cleanup()
