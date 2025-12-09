#!/usr/bin/env python3
"""
Test script to verify that all imports work correctly.
"""

print("Testing imports...")

try:
    from proto import FreeFire_pb2
    print("✓ FreeFire_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import FreeFire_pb2: {e}")

try:
    from proto import main_pb2
    print("✓ main_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import main_pb2: {e}")

try:
    from proto import AccountPersonalShow_pb2
    print("✓ AccountPersonalShow_pb2 imported successfully")
except Exception as e:
    print(f"✗ Failed to import AccountPersonalShow_pb2: {e}")

try:
    # Test direct imports as used in app.py
    from proto.FreeFire_pb2 import LoginReq, LoginRes
    print("✓ Direct imports from FreeFire_pb2 work")
except Exception as e:
    print(f"✗ Failed direct imports from FreeFire_pb2: {e}")

try:
    from proto.main_pb2 import GetPlayerPersonalShow
    print("✓ Direct imports from main_pb2 work")
except Exception as e:
    print(f"✗ Failed direct imports from main_pb2: {e}")

try:
    from proto.AccountPersonalShow_pb2 import AccountPersonalShowInfo
    print("✓ Direct imports from AccountPersonalShow_pb2 work")
except Exception as e:
    print(f"✗ Failed direct imports from AccountPersonalShow_pb2: {e}")

print("Import test completed.")