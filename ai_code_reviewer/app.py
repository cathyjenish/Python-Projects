import streamlit as st
import os
import pandas as pd
from datetime import datetime
from language_utils import detect_language, get_supported_extensions, get_language_name
from analysis_base import get_analyzer

def analyze_code(code, filename="code.py"):
    """Comprehensive code analysis for multiple languages"""
    language = detect_language(filename)
    
    if not language:
        return {
            'error': f"Unsupported file type: {filename}. Supported extensions: {', '.join(get_supported_extensions())}",
            'original_code': code,
            'language': 'unknown'
        }
    
    try:
        analyzer = get_analyzer(language, filename)
        return analyzer.analyze(code, filename)
    except Exception as e:
        return {
            'error': f"Error analyzing {filename}: {str(e)}",
            'original_code': code,
            'language': language
        }

def create_analysis_report(analysis_results, filename: str):
    """Create a comprehensive analysis report for multiple languages"""
    language = analysis_results.get('language', 'unknown')
    
    report = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'language': language,
        'filename': filename,
        'suggestions': []
    }
    
    # Language-specific analysis metrics
    if language == 'python':
        flake8_output = analysis_results.get('flake8', '') or ''
        black_output = analysis_results.get('black', '') or ''
        radon_output = analysis_results.get('radon', '') or ''
        
        report.update({
            'flake8_issues': len(flake8_output.split('\n')) if flake8_output else 0,
            'black_issues': 'No issues' if 'unchanged' in black_output else 'Formatting needed',
            'complexity_analysis': radon_output
        })
        
        # Add Python-specific suggestions
        if report['flake8_issues'] > 0:
            report['suggestions'].append(f"Fix {report['flake8_issues']} style issues identified by flake8")
        
        if report['black_issues'] == 'Formatting needed':
            report['suggestions'].append("Apply black formatting to improve code style")
        
        if radon_output and 'complexity' in radon_output.lower():
            report['suggestions'].append("Consider refactoring complex functions identified by radon")
    
    elif language == 'javascript':
        eslint_output = analysis_results.get('eslint', '') or ''
        report['eslint_issues'] = len(eslint_output.split('\n')) if eslint_output else 0
        
        if report['eslint_issues'] > 0:
            report['suggestions'].append(f"Fix {report['eslint_issues']} issues identified by ESLint")
    
    elif language == 'css':
        stylelint_output = analysis_results.get('stylelint', '') or ''
        report['stylelint_issues'] = len(stylelint_output.split('\n')) if stylelint_output else 0
        
        if report['stylelint_issues'] > 0:
            report['suggestions'].append(f"Fix {report['stylelint_issues']} issues identified by Stylelint")
    
    elif language == 'html':
        htmlhint_output = analysis_results.get('htmlhint', '') or ''
        report['htmlhint_issues'] = len(htmlhint_output.split('\n')) if htmlhint_output else 0
        
        if report['htmlhint_issues'] > 0:
            report['suggestions'].append(f"Fix {report['htmlhint_issues']} issues identified by HTMLHint")
    
    elif language == 'java':
        checkstyle_result = analysis_results.get('checkstyle', {})
        pmd_result = analysis_results.get('pmd', {})
        spotbugs_result = analysis_results.get('spotbugs', {})
        
        checkstyle_output = checkstyle_result.get('stdout', '') if isinstance(checkstyle_result, dict) else ''
        pmd_output = pmd_result.get('stdout', '') if isinstance(pmd_result, dict) else ''
        spotbugs_output = spotbugs_result.get('stdout', '') if isinstance(spotbugs_result, dict) else ''
        
        report.update({
            'checkstyle_issues': len(checkstyle_output.split('\n')) if checkstyle_output else 0,
            'pmd_issues': len(pmd_output.split('\n')) if pmd_output else 0,
            'spotbugs_issues': len(spotbugs_output.split('\n')) if spotbugs_output else 0
        })
        
        if report['checkstyle_issues'] > 0:
            report['suggestions'].append(f"Fix {report['checkstyle_issues']} style issues identified by Checkstyle")
        if report['pmd_issues'] > 0:
            report['suggestions'].append(f"Fix {report['pmd_issues']} issues identified by PMD")
        if report['spotbugs_issues'] > 0:
            report['suggestions'].append(f"Fix {report['spotbugs_issues']} bug patterns identified by SpotBugs")
    
    elif language == 'cpp':
        clang_tidy_output = analysis_results.get('clang_tidy', '') or ''
        cppcheck_output = analysis_results.get('cppcheck', '') or ''
        
        report.update({
            'clang_tidy_issues': len(clang_tidy_output.split('\n')) if clang_tidy_output else 0,
            'cppcheck_issues': len(cppcheck_output.split('\n')) if cppcheck_output else 0
        })
        
        if report['clang_tidy_issues'] > 0:
            report['suggestions'].append(f"Fix {report['clang_tidy_issues']} issues identified by clang-tidy")
        if report['cppcheck_issues'] > 0:
            report['suggestions'].append(f"Fix {report['cppcheck_issues']} issues identified by cppcheck")
    
    return report

def main():
    st.set_page_config(page_title="AI Code Reviewer", page_icon="🔍", layout="wide")
    
    st.title("🔍 AI Code Reviewer")
    st.markdown("Analyze and improve code quality across multiple programming languages automatically.")
    
    # Get supported extensions for the file uploader
    supported_extensions = get_supported_extensions()
    file_types = [ext.replace('.', '') for ext in supported_extensions]
    
    # File upload section
    uploaded_file = st.file_uploader(
        f"Upload a code file ({', '.join(file_types)})", 
        type=file_types
    )
    
    # Code input section
    st.subheader("Or paste your code below:")
    code_input = st.text_area("Code:", height=200, placeholder="Paste your code here...")
    
    code_to_analyze = None
    filename = "code.txt"
    selected_language = None
    
    if uploaded_file is not None:
        code_to_analyze = uploaded_file.read().decode()
        filename = uploaded_file.name
    elif code_input:
        code_to_analyze = code_input
        # Add language selection dropdown for pasted code
        supported_extensions = get_supported_extensions()
        language_options = [get_language_name(ext) for ext in supported_extensions]
        language_options = [lang for lang in language_options if lang is not None]
        selected_language = st.selectbox("Select language of pasted code", options=language_options)
    
    if code_to_analyze:
        col1, col2 = st.columns(2)
        
        # Detect language for syntax highlighting
        if uploaded_file is not None:
            language = detect_language(filename)
        else:
            # Map selected language back to language code used in analysis
            lang_map = {
                'Python': 'python',
                'JavaScript': 'javascript',
                'CSS': 'css',
                'HTML': 'html',
                'Java': 'java',
                'C++': 'cpp'
            }
            language = lang_map.get(selected_language.lower().capitalize(), 'python') if selected_language else 'python'
        
        code_language = language if language else 'python'
        
        with col1:
            st.subheader("Original Code")
            st.code(code_to_analyze, language=code_language)
        
        if st.button("🚀 Analyze Code", type="primary"):
            with st.spinner("Analyzing code..."):
                # Pass language to analyze_code by overriding filename extension
                if uploaded_file is None and selected_language:
                    # Create a fake filename with the selected language extension
                    ext_map = {
                        'python': '.py',
                        'javascript': '.js',
                        'css': '.css',
                        'html': '.html',
                        'java': '.java',
                        'cpp': '.cpp'
                    }
                    fake_ext = ext_map.get(language, '.txt')
                    fake_filename = "code" + fake_ext
                    analysis_results = analyze_code(code_to_analyze, fake_filename)
                else:
                    analysis_results = analyze_code(code_to_analyze, filename)
                
                if 'error' in analysis_results:
                    st.error(analysis_results['error'])
                    return
                
                report = create_analysis_report(analysis_results, filename)
                language_name = get_language_name('.' + filename.split('.')[-1]) if '.' in filename else 'Unknown'
                
                # Display results
                st.subheader(f"📊 Analysis Results - {language_name}")
                
                # Language-specific metrics display
                if report['language'] == 'python':
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Flake8 Issues", report.get('flake8_issues', 0))
                    with col2:
                        st.metric("Formatting", report.get('black_issues', 'No issues'))
                    with col3:
                        st.metric("Suggestions", len(report['suggestions']))
                
                elif report['language'] == 'javascript':
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("ESLint Issues", report.get('eslint_issues', 0))
                    with col2:
                        st.metric("Suggestions", len(report['suggestions']))
                
                elif report['language'] == 'css':
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Stylelint Issues", report.get('stylelint_issues', 0))
                    with col2:
                        st.metric("Suggestions", len(report['suggestions']))
                
                elif report['language'] == 'html':
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("HTMLHint Issues", report.get('htmlhint_issues', 0))
                    with col2:
                        st.metric("Suggestions", len(report['suggestions']))
                
                elif report['language'] == 'java':
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Checkstyle Issues", report.get('checkstyle_issues', 0))
                    with col2:
                        st.metric("PMD Issues", report.get('pmd_issues', 0))
                    with col3:
                        st.metric("SpotBugs Issues", report.get('spotbugs_issues', 0))
                    with col4:
                        st.metric("Suggestions", len(report['suggestions']))
                
                elif report['language'] == 'cpp':
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("clang-tidy Issues", report.get('clang_tidy_issues', 0))
                    with col2:
                        st.metric("cppcheck Issues", report.get('cppcheck_issues', 0))
                    with col3:
                        st.metric("Suggestions", len(report['suggestions']))
                
                # Detailed analysis sections
                st.subheader("🔍 Detailed Analysis")
                
                # Language-specific analysis expanders
                if report['language'] == 'python':
                    with st.expander("Flake8 Analysis (Style Guide)"):
                        if analysis_results.get('flake8'):
                            st.text(analysis_results['flake8'])
                        else:
                            st.success("No style issues found! 🎉")
                    
                    with st.expander("Black Formatting Analysis"):
                        if analysis_results.get('black'):
                            st.text(analysis_results['black'])
                        else:
                            st.success("Code is properly formatted! 🎉")
                    
                    with st.expander("Radon Complexity Analysis"):
                        st.text(analysis_results.get('radon', 'No complexity analysis available'))
                
                elif report['language'] == 'javascript':
                    with st.expander("ESLint Analysis"):
                        if analysis_results.get('eslint'):
                            st.text(analysis_results['eslint'])
                        else:
                            st.success("No ESLint issues found! 🎉")
                
                elif report['language'] == 'css':
                    with st.expander("Stylelint Analysis"):
                        if analysis_results.get('stylelint'):
                            st.text(analysis_results['stylelint'])
                        else:
                            st.success("No Stylelint issues found! 🎉")
                
                elif report['language'] == 'html':
                    with st.expander("HTMLHint Analysis"):
                        if analysis_results.get('htmlhint'):
                            st.text(analysis_results['htmlhint'])
                        else:
                            st.success("No HTMLHint issues found! 🎉")
                
                elif report['language'] == 'java':
                    with st.expander("Checkstyle Analysis"):
                        checkstyle_result = analysis_results.get('checkstyle', {})
                        if isinstance(checkstyle_result, dict) and checkstyle_result.get('stdout'):
                            st.text(checkstyle_result['stdout'])
                        else:
                            st.success("No Checkstyle issues found! 🎉")
                    with st.expander("PMD Analysis"):
                        pmd_result = analysis_results.get('pmd', {})
                        if isinstance(pmd_result, dict) and pmd_result.get('stdout'):
                            st.text(pmd_result['stdout'])
                        else:
                            st.success("No PMD issues found! 🎉")
                    with st.expander("SpotBugs Analysis"):
                        spotbugs_result = analysis_results.get('spotbugs', {})
                        if isinstance(spotbugs_result, dict) and spotbugs_result.get('stdout'):
                            st.text(spotbugs_result['stdout'])
                        else:
                            st.success("No SpotBugs issues found! 🎉")
                
                elif report['language'] == 'cpp':
                    with st.expander("clang-tidy Analysis"):
                        st.text(analysis_results.get('clang_tidy', 'No clang-tidy analysis available'))
                    with st.expander("cppcheck Analysis"):
                        st.text(analysis_results.get('cppcheck', 'No cppcheck analysis available'))
                
                # Formatted code
                if analysis_results.get('formatted_code'):
                    with col2:
                        st.subheader("✨ Formatted Code")
                        st.code(analysis_results['formatted_code'], language=code_language)
                
                # Suggestions
                if report['suggestions']:
                    st.subheader("💡 Improvement Suggestions")
                    for i, suggestion in enumerate(report['suggestions'], 1):
                        st.write(f"{i}. {suggestion}")
                else:
                    st.success("🎉 No improvement suggestions! Your code looks great!")
                
                # Export report
                st.subheader("📋 Export Report")
                report_text = f"""
Multi-Language Code Review Report
Generated: {report['timestamp']}
File: {filename}
Language: {language_name}

SUMMARY:
"""
                
                # Language-specific summary
                if report['language'] == 'python':
                    report_text += f"- Flake8 Issues: {report.get('flake8_issues', 0)}\n- Formatting Status: {report.get('black_issues', 'No issues')}\n"
                elif report['language'] == 'javascript':
                    report_text += f"- ESLint Issues: {report.get('eslint_issues', 0)}\n"
                elif report['language'] == 'css':
                    report_text += f"- Stylelint Issues: {report.get('stylelint_issues', 0)}\n"
                elif report['language'] == 'html':
                    report_text += f"- HTMLHint Issues: {report.get('htmlhint_issues', 0)}\n"
                elif report['language'] == 'java':
                    report_text += f"- Checkstyle Issues: {report.get('checkstyle_issues', 0)}\n- PMD Issues: {report.get('pmd_issues', 0)}\n- SpotBugs Issues: {report.get('spotbugs_issues', 0)}\n"
                elif report['language'] == 'cpp':
                    report_text += f"- clang-tidy Issues: {report.get('clang_tidy_issues', 0)}\n- cppcheck Issues: {report.get('cppcheck_issues', 0)}\n"
                
                report_text += f"- Suggestions: {len(report['suggestions'])}\n\nDETAILED ANALYSIS:\n"
                
                # Add detailed analysis outputs
                for key, value in analysis_results.items():
                    if key not in ['original_code', 'formatted_code', 'language'] and value:
                        if isinstance(value, dict) and 'stdout' in value:
                            output_text = value['stdout']
                        else:
                            output_text = str(value)
                        report_text += f"\n{key.upper()} Output:\n{output_text}\n"
                
                report_text += "\nSUGGESTIONS:\n" + "\n".join([f"- {suggestion}" for suggestion in report['suggestions']])
                
                # Add formatted code to the report if available
                if analysis_results.get('formatted_code'):
                    report_text += f"\n\nFORMATTED CODE:\n{analysis_results['formatted_code']}"
                
                st.download_button(
                    label="📥 Download Full Report",
                    data=report_text,
                    file_name=f"code_review_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )

if __name__ == "__main__":
    main()
