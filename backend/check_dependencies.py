"""
Dependency checker for IntelliFresh backend
Checks if all required packages are installed before installing
"""

import sys
import subprocess

REQUIRED_PACKAGES = {
    'fastapi': 'fastapi',
    'uvicorn': 'uvicorn',
    'python-multipart': 'multipart',
    'opencv-python': 'cv2',
    'tensorflow': 'tensorflow',
    'numpy': 'numpy',
    'pandas': 'pandas',
    'scikit-learn': 'sklearn',
    'joblib': 'joblib'
}

def check_package(import_name):
    """Check if a package can be imported"""
    try:
        __import__(import_name)
        return True
    except ImportError:
        return False

def main():
    """Check all dependencies and return exit code"""
    missing_packages = []
    
    print("🔍 Checking dependencies...")
    
    for package_name, import_name in REQUIRED_PACKAGES.items():
        if check_package(import_name):
            print(f"  ✓ {package_name}")
        else:
            print(f"  ✗ {package_name} (missing)")
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\n❌ Missing {len(missing_packages)} package(s)")
        print("📦 Installing missing dependencies...")
        return 1  # Need to install
    else:
        print("\n✅ All dependencies are installed!")
        return 0  # All good

if __name__ == "__main__":
    sys.exit(main())
