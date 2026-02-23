#!/usr/bin/env python3
"""Discover Eufy devices on your account"""

import os
import sys

# Add skill to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from eufy_robot import discover_devices

if __name__ == "__main__":
    print("🔍 Discovering Eufy devices...")
    print()
    
    # Check for credentials
    email = os.getenv('EUFY_EMAIL')
    password = os.getenv('EUFY_PASSWORD')
    
    if not email or not password:
        print("⚠️  Please set EUFY_EMAIL and EUFY_PASSWORD environment variables")
        print()
        print("Example:")
        print("  export EUFY_EMAIL='your-email@example.com'")
        print("  export EUFY_PASSWORD='your-password'")
        print("  python3 discover_devices.py")
        sys.exit(1)
    
    result = discover_devices(email, password)
    print(result)
    
    print()
    print("💡 Add your device ID to ~/.openclaw/openclaw.json:")
    print('  "skills": {')
    print('    "eufy-robot": {')
    print('      "email": "your-email",')
    print('      "password": "your-password",')
    print('      "device_id": "DEVICE_ID_FROM_ABOVE"')
    print('    }')
    print('  }')
