import os
from typing import Dict, Any, Optional
from analysis_base import BaseAnalyzer


class JavaAnalyzer(BaseAnalyzer):
    """Enhanced analyzer for Java code using multiple tools."""

    def __init__(self, filename: str):
        super().__init__('java')
        self.filename = filename

    def _safe_run(self, command: list, tool_name: str) -> Dict[str, Any]:
        """
        Wrapper for running external tools with error handling.
        """
        result = self.run_command(command)
        if not result["success"]:
            return {
                "tool": tool_name,
                "success": False,
                "stdout": "",
                "stderr": result.get("stderr", f"{tool_name} failed to run"),
            }
        return {
            "tool": tool_name,
            "success": True,
            "stdout": result.get("stdout", ""),
            "stderr": result.get("stderr", ""),
        }

    def analyze_with_checkstyle(self, file_path: str) -> Dict[str, Any]:
        """Run Checkstyle analysis on the code."""
        return self._safe_run(["checkstyle", file_path], "Checkstyle")

    def analyze_with_pmd(self, file_path: str) -> Dict[str, Any]:
        """Run PMD analysis on the code."""
        return self._safe_run(["pmd", "check", file_path], "PMD")

    def analyze_with_spotbugs(self, file_path: str) -> Dict[str, Any]:
        """Run SpotBugs analysis on the code."""
        return self._safe_run(["spotbugs", file_path], "SpotBugs")

    def format_code(self, code: str, filename: str) -> Optional[str]:
        """
        Format Java code using Google Java Format and return the formatted code.
        Returns None if formatting fails.
        """
        temp_file_path = self.create_temp_file(code, ".java")
        try:
            result = self._safe_run(
                ["google-java-format", "--replace", temp_file_path], "GoogleJavaFormat"
            )
            if result["success"]:
                with open(temp_file_path, "r", encoding="utf-8") as f:
                    return f.read()
            return None
        finally:
            self.cleanup()

    def analyze(self, code: str, filename: str) -> Dict[str, Any]:
        """
        Comprehensive Java code analysis with Checkstyle, PMD, SpotBugs,
        and Google Java Format.
        """
        temp_file_path = self.create_temp_file(code, ".java")
        results = {}

        try:
            # Run static analysis tools
            results["checkstyle"] = self.analyze_with_checkstyle(temp_file_path)
            results["pmd"] = self.analyze_with_pmd(temp_file_path)
            results["spotbugs"] = self.analyze_with_spotbugs(temp_file_path)

            # Try formatting
            results["formatted_code"] = self.format_code(code, filename)
            results["original_code"] = code
            results["language"] = "java"

        finally:
            self.cleanup()

        return results
