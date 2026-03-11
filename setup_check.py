#!/usr/bin/env python3
"""
Quick setup script to verify installation and configuration
"""
import os
import sys
from pathlib import Path


def check_python_version():
    """Check if Python version is 3.8+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True


def check_env_file():
    """Check if .env file exists"""
    if Path('.env').exists():
        print("✅ .env file found")
        return True
    else:
        print("⚠️  .env file not found")
        print("   Copy .env.example to .env and configure your database settings")
        return False


def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'pandas',
        'sqlalchemy',
        'plotly',
        'dash',
        'psycopg2',
        'jinja2',
        'python-dotenv'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing.append(package)
    
    if missing:
        print("\n⚠️  Missing packages. Install with:")
        print("   pip install -r requirements.txt")
        return False
    return True


def check_directory_structure():
    """Check if required directories exist"""
    required_dirs = [
        'src/database',
        'src/analytics',
        'src/dashboards',
        'src/reports',
        'sql',
        'exports',
        'tests'
    ]
    
    for dir_path in required_dirs:
        if Path(dir_path).exists():
            print(f"✅ {dir_path}/")
        else:
            print(f"❌ {dir_path}/ not found")
            return False
    return True


def main():
    """Run all checks"""
    print("=" * 60)
    print("Employee Training Analytics - Setup Verification")
    print("=" * 60)
    
    print("\n📋 Checking Python version...")
    python_ok = check_python_version()
    
    print("\n📋 Checking directory structure...")
    dirs_ok = check_directory_structure()
    
    print("\n📋 Checking environment configuration...")
    env_ok = check_env_file()
    
    print("\n📋 Checking dependencies...")
    deps_ok = check_dependencies()
    
    print("\n" + "=" * 60)
    if python_ok and dirs_ok and deps_ok:
        print("✅ All checks passed!")
        print("\nNext steps:")
        if not env_ok:
            print("1. Configure .env file with your database settings")
            print("2. Run: python scripts/load_sample_data.py (optional)")
            print("3. Run: python main.py dashboard")
        else:
            print("1. Set up your database using sql/schema.sql")
            print("2. Run: python scripts/load_sample_data.py (optional)")
            print("3. Run: python main.py dashboard")
    else:
        print("❌ Some checks failed. Please review the output above.")
        print("\nRefer to QUICKSTART.md for detailed setup instructions.")
    print("=" * 60)


if __name__ == '__main__':
    main()
