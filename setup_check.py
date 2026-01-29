"""
Quick Setup and Test Script
This script helps verify your environment and configuration.
"""

import sys
import json

def _pick_symbol(preferred: str, fallback: str) -> str:
    """
    Return preferred symbol if stdout can encode it, else fallback.
    Prevents UnicodeEncodeError on Windows consoles using legacy code pages.
    """
    encoding = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        preferred.encode(encoding)
        return preferred
    except Exception:
        return fallback


OK = _pick_symbol("[OK]", "[OK]")
ERR = _pick_symbol("[ERR]", "[ERR]")
WARN = _pick_symbol("[WARN]", "[WARN]")

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    print(f"{OK} Python version: {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"{ERR} Error: Python 3.7 or higher is required")
        return False
    return True

def check_paho_mqtt():
    """Check if paho-mqtt is installed."""
    try:
        import paho.mqtt.client as mqtt
        print(f"{OK} paho-mqtt library is installed")
        return True
    except ImportError:
        print(f"{ERR} paho-mqtt is NOT installed")
        print("  Run: pip install paho-mqtt")
        return False

def check_config_file():
    """Check if config.json exists and is valid."""
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        print(f"{OK} config.json file found and valid")
        
        # Check for placeholder credentials
        username = config['mqtt']['username']
        password = config['mqtt']['password']
        
        if 'your-hivemq-username' in username or 'your-hivemq-password' in password:
            print(f"{WARN} WARNING: Default credentials detected in config.json")
            print("  Please update your HiveMQ username and password before running!")
            return False
        else:
            print(f"{OK} MQTT credentials are configured")
        
        return True
        
    except FileNotFoundError:
        print(f"{ERR} config.json file not found")
        return False
    except json.JSONDecodeError:
        print(f"{ERR} config.json is not valid JSON")
        return False
    except Exception as e:
        print(f"{ERR} Error reading config.json: {e}")
        return False

def main():
    print("=" * 60)
    print("IoT SENSOR EMULATOR - SETUP VERIFICATION")
    print("=" * 60)
    print()
    
    all_checks_passed = True
    
    # Run checks
    if not check_python_version():
        all_checks_passed = False
    
    if not check_paho_mqtt():
        all_checks_passed = False
    
    if not check_config_file():
        all_checks_passed = False
    
    print()
    print("=" * 60)
    
    if all_checks_passed:
        print(f"{OK} ALL CHECKS PASSED!")
        print()
        print("You are ready to run the emulator:")
        print("  python sensor_emulator.py")
    else:
        print(f"{ERR} SOME CHECKS FAILED")
        print()
        print("Please fix the issues above before running the emulator.")
        print()
        print("Quick fixes:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Update config.json with your HiveMQ credentials")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
