"""
Desktop App Test - Quick verification
"""
import sys
import os

def test_desktop_imports():
    """Test if desktop app dependencies are available"""
    print("\n🔍 Testing Desktop App Dependencies...")
    
    try:
        import PyQt5
        print("✅ PyQt5 is installed")
    except ImportError:
        print("❌ PyQt5 is not installed")
        return False
    
    try:
        import matplotlib
        print("✅ Matplotlib is installed")
    except ImportError:
        print("❌ Matplotlib is not installed")
        return False
    
    try:
        import pandas
        print("✅ Pandas is installed")
    except ImportError:
        print("❌ Pandas is not installed")
        return False
    
    try:
        import requests
        print("✅ Requests is installed")
    except ImportError:
        print("❌ Requests is not installed")
        return False
    
    return True

def test_desktop_files():
    """Test if desktop app files exist"""
    print("\n🔍 Testing Desktop App Files...")
    
    base_path = 'frontend-desktop' if os.path.exists('frontend-desktop') else '.'
    required_files = [
        f'{base_path}/main.py',
        f'{base_path}/ui/main_window.py',
        f'{base_path}/ui/login_widget.py',
        f'{base_path}/ui/dashboard_widget.py',
        f'{base_path}/ui/upload_widget.py',
        f'{base_path}/ui/data_widget.py',
        f'{base_path}/ui/history_widget.py',
        f'{base_path}/services/api_client.py',
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} not found")
            all_exist = False
    
    return all_exist

def main():
    print("="*60)
    print("🖥️  Desktop Application Test")
    print("="*60)
    
    results = {
        'Dependencies': test_desktop_imports(),
        'Files': test_desktop_files()
    }
    
    print("\n" + "="*60)
    print("📊 Test Results Summary")
    print("="*60)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:20} {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 Desktop app is ready to launch!")
        print("\n📝 To start desktop app:")
        print("cd frontend-desktop")
        print("venv\\Scripts\\activate")
        print("py main.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    print("="*60)
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())
