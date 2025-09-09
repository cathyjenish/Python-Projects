import os
import subprocess
import sys
from typing import Dict, List, Optional

def detect_language(filename: str) -> Optional[str]:
    """Detect programming language based on file extension."""
    extension = os.path.splitext(filename)[1].lower()
    
    language_map = {
        '.py': 'python',
        '.js': 'javascript',
        '.css': 'css',
        '.html': 'html',
        '.java': 'java',
        '.cpp': 'cpp',
    }
    
    return language_map.get(extension)

def get_supported_extensions() -> List[str]:
    """Get list of supported file extensions."""
    return ['.py', '.js', '.css', '.html', '.java', '.cpp']

def get_language_name(extension: str) -> Optional[str]:
    """Get language name from extension."""
    language_names = {
        '.py': 'Python',
        '.js': 'JavaScript',
        '.css': 'CSS',
        '.html': 'HTML',
        '.java': 'Java',
        '.cpp': 'C++',
    }
    return language_names.get(extension.lower())

def is_tool_installed(tool_name: str) -> bool:
    """Check if a command-line tool is installed and available."""
    try:
        if tool_name == 'npm':
            # Check for npm packages differently
            result = subprocess.run(['npm', 'list', '-g', tool_name], 
                                  capture_output=True, text=True)
            return result.returncode == 0
        else:
            result = subprocess.run([tool_name, '--version'], 
                                  capture_output=True, text=True)
            return result.returncode == 0
    except (FileNotFoundError, subprocess.SubprocessError):
        return False

def get_required_tools(language: str) -> List[str]:
    """Get list of required tools for a specific language."""
    tools = {
        'python': ['flake8', 'black', 'radon'],
        'javascript': ['eslint', 'prettier'],
        'css': ['stylelint'],
        'html': ['htmlhint'],
        'java': ['checkstyle', 'pmd', 'spotbugs', 'google-java-format'],
        'cpp': ['clang-tidy', 'cppcheck', 'clang-format']
    }
    return tools.get(language, [])

def check_language_support(language: str) -> Dict[str, bool]:
    """Check which tools are available for a specific language."""
    required_tools = get_required_tools(language)
    available_tools = {}
    
    for tool in required_tools:
        available_tools[tool] = is_tool_installed(tool)
    
    return available_tools

def get_missing_tools(language: str) -> List[str]:
    """Get list of missing tools for a specific language."""
    available_tools = check_language_support(language)
    return [tool for tool, available in available_tools.items() if not available]

def get_installation_commands(language: str) -> Dict[str, str]:
    """Get installation commands for missing tools."""
    installation_commands = {
        'eslint': 'npm install -g eslint',
        'prettier': 'npm install -g prettier',
        'stylelint': 'npm install -g stylelint',
        'htmlhint': 'npm install -g htmlhint',
        'checkstyle': 'Download from https://checkstyle.org',
        'pmd': 'Download from https://pmd.github.io',
        'spotbugs': 'Download from https://spotbugs.github.io',
        'google-java-format': 'Download from https://github.com/google/google-java-format',
        'clang-tidy': 'apt-get install clang-tidy or brew install llvm',
        'cppcheck': 'apt-get install cppcheck or brew install cppcheck',
        'clang-format': 'apt-get install clang-format or brew install llvm'
    }
    
    missing_tools = get_missing_tools(language)
    return {tool: installation_commands.get(tool, 'Unknown installation method') 
            for tool in missing_tools}
