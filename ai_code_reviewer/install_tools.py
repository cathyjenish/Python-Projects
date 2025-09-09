#!/usr/bin/env python3
"""
Installation script for AI Code Reviewer tools.
This script installs the required Python packages for code analysis.
"""

import subprocess
import sys

def install_packages():
    """Install required packages"""
    packages = [
        'streamlit==1.28.1',
        'flake8==6.1.0',
        'black==23.11.0',
        'radon==6.0.1',
        'pandas==2.1.3',
        'plotly==5.18.0'
    ]
    
    print("Installing required packages...")
    for package in packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✓ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {package}")
    
    print("\nInstallation completed!")

if __name__ == "__main__":
    install_packages()
