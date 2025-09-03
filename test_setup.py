#!/usr/bin/env python3
"""
Test script to verify the investing tool setup
Run this to check if everything is working correctly
"""

import sys
import importlib

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    required_modules = [
        'pandas',
        'numpy',
        'requests',
        'binance',
        'ccxt',
        'yfinance',
        'plotly',
        'dash'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Please install missing dependencies with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All required modules imported successfully!")
        return True

def test_local_modules():
    """Test if local modules can be imported"""
    print("\n🔍 Testing local modules...")
    
    local_modules = [
        'config',
        'binance_client',
        'data_analyzer',
        'main'
    ]
    
    failed_imports = []
    
    for module in local_modules:
        try:
            importlib.import_module(module)
            print(f"  ✅ {module}")
        except ImportError as e:
            print(f"  ❌ {module}: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ Failed to import local modules: {', '.join(failed_imports)}")
        return False
    else:
        print("\n✅ All local modules imported successfully!")
        return True

def test_config():
    """Test configuration loading"""
    print("\n🔍 Testing configuration...")
    
    try:
        from config import Config
        
        # Check if API keys are loaded
        if Config.BINANCE_API_KEY and Config.BINANCE_SECRET_KEY:
            print("  ✅ API keys loaded")
            print(f"  📝 API Key: {Config.BINANCE_API_KEY[:10]}...")
            print(f"  📝 Secret: {Config.BINANCE_SECRET_KEY[:10]}...")
        else:
            print("  ❌ API keys not found")
            return False
        
        # Check supported symbols
        if Config.SUPPORTED_SYMBOLS:
            print(f"  ✅ {len(Config.SUPPORTED_SYMBOLS)} supported symbols configured")
        else:
            print("  ❌ No supported symbols configured")
            return False
        
        print("\n✅ Configuration loaded successfully!")
        return True
        
    except Exception as e:
        print(f"  ❌ Configuration error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Investing Tool Setup Test")
    print("=" * 40)
    
    # Test imports
    imports_ok = test_imports()
    
    # Test local modules
    local_modules_ok = test_local_modules()
    
    # Test configuration
    config_ok = test_config()
    
    print("\n" + "=" * 40)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 40)
    
    if imports_ok and local_modules_ok and config_ok:
        print("🎉 ALL TESTS PASSED!")
        print("\n✅ Your investing tool is ready to use!")
        print("\n🚀 Quick start commands:")
        print("  python main.py --account          # Check account")
        print("  python main.py --analyze          # Analyze markets")
        print("  python main.py --interactive      # Interactive mode")
        return True
    else:
        print("❌ SOME TESTS FAILED!")
        print("\n🔧 Please fix the issues above before using the tool.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)


