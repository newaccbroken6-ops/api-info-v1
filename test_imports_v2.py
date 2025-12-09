#!/usr/bin/env python3
"""
Test script to verify that the new import approach works correctly.
"""

print("Testing new import approach...")

import os
import sys

# Add the current directory to Python path to ensure proto package is found
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    # Using direct imports with error handling for better compatibility
    try:
        from proto import FreeFire_pb2, main_pb2, AccountPersonalShow_pb2
        print("✓ Primary import method successful")
    except ImportError:
        # Fallback for environments where the above doesn't work
        import proto.FreeFire_pb2 as FreeFire_pb2
        import proto.main_pb2 as main_pb2
        import proto.AccountPersonalShow_pb2 as AccountPersonalShow_pb2
        print("✓ Fallback import method successful")
    
    # Test that we can access the classes
    login_req = FreeFire_pb2.LoginReq()
    get_player = main_pb2.GetPlayerPersonalShow()
    account_info = AccountPersonalShow_pb2.AccountPersonalShowInfo()
    
    print("✓ All protobuf classes instantiated successfully")
    print("New import approach test completed successfully!")
    
except Exception as e:
    print(f"✗ Failed: {e}")
    import traceback
    traceback.print_exc()