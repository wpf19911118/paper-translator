#!/usr/bin/env python3
"""
Test script for Paper Translator
验证所有核心功能是否正常工作
"""

import sys
import os

def test_imports():
    """测试依赖导入"""
    print("Testing imports...")
    try:
        from pypdf import PdfReader
        print("[OK] pypdf imported")
    except ImportError as e:
        print(f"[FAIL] pypdf import failed: {e}")
        return False
    
    try:
        import fitz
        print("[OK] PyMuPDF imported")
    except ImportError as e:
        print(f"[FAIL] PyMuPDF import failed: {e}")
        return False
    
    try:
        from PIL import Image
        print("[OK] Pillow imported")
    except ImportError as e:
        print(f"[FAIL] Pillow import failed: {e}")
        return False
    
    return True


def test_pdf_reader():
    """测试PDFReader类"""
    print("\nTesting PDFReader...")
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
    
    try:
        from pdf_reader import PDFReader
        print("[OK] PDFReader imported")
        
        # 检查类方法
        methods = ['extract_text', 'extract_toc', 'extract_images', 'page_to_image']
        for method in methods:
            if hasattr(PDFReader, method):
                print(f"[OK] Method {method} exists")
            else:
                print(f"[FAIL] Method {method} missing")
                return False
        
        return True
    except ImportError as e:
        print(f"[FAIL] PDFReader import failed: {e}")
        return False
    except Exception as e:
        print(f"[FAIL] Unexpected error: {e}")
        return False


def test_templates():
    """测试模板文件"""
    print("\nTesting templates...")
    templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
    
    templates = [
        'zh_translation.md',
        'en_translation.md', 
        'jp_translation.md'
    ]
    
    for template in templates:
        path = os.path.join(templates_dir, template)
        if os.path.exists(path):
            print(f"[OK] {template} exists")
        else:
            print(f"[FAIL] {template} missing")
            return False
    
    return True


def test_terminology():
    """测试术语表模板"""
    print("\nTesting terminology...")
    terminology_path = os.path.join(
        os.path.dirname(__file__), 
        'src', 'terminology', 'template.md'
    )
    
    if os.path.exists(terminology_path):
        print("[OK] terminology/template.md exists")
        return True
    else:
        print("[FAIL] terminology/template.md missing")
        return False


def main():
    print("=" * 60)
    print("Paper Translator - 功能测试")
    print("=" * 60)
    
    all_passed = True
    
    if not test_imports():
        all_passed = False
    
    if not test_pdf_reader():
        all_passed = False
    
    if not test_templates():
        all_passed = False
    
    if not test_terminology():
        all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("[SUCCESS] All tests passed! Paper Translator is ready.")
        print("\nNext steps:")
        print("1. See DEPLOY.md to publish to GitHub")
        print("2. Or see docs/QUICKSTART.md to get started")
    else:
        print("[WARNING] Some tests failed. Check dependencies.")
        print("\nRun: pip install -r requirements.txt")
    print("=" * 60)
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
