#!/usr/bin/env python3
"""
Quick Test Script for LLM Analysis Quiz Solver
"""

import requests
import os
import sys
from dotenv import load_dotenv

def main():
    print("=" * 70)
    print("LLM Analysis Quiz Solver - Quick Test Script")
    print("=" * 70)
    
    # Load environment variables
    load_dotenv()
    
    EMAIL = os.getenv("EMAIL")
    SECRET = os.getenv("SECRET")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # Check environment variables
    print("\n[STEP 1] Checking Environment Variables...")
    all_env_ok = True
    
    if EMAIL:
        print(f"  ✓ EMAIL: {EMAIL}")
    else:
        print("  ✗ EMAIL: NOT SET")
        all_env_ok = False
    
    if SECRET:
        print(f"  ✓ SECRET: Set (length: {len(SECRET)})")
    else:
        print("  ✗ SECRET: NOT SET")
        all_env_ok = False
    
    if GOOGLE_API_KEY:
        print(f"  ✓ GOOGLE_API_KEY: Set (length: {len(GOOGLE_API_KEY)})")
    else:
        print("  ✗ GOOGLE_API_KEY: NOT SET")
        all_env_ok = False
    
    if not all_env_ok:
        print("\n❌ FAILED: Some environment variables are missing!")
        print("Please create a .env file with EMAIL, SECRET, and GOOGLE_API_KEY")
        sys.exit(1)
    
    # Ask for base URL
    print("\n[STEP 2] Select Testing Mode")
    print("  1. Local testing (http://localhost:7860)")
    print("  2. HuggingFace testing (enter your Space URL)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        BASE_URL = "http://localhost:7860"
        print(f"\n✓ Testing locally: {BASE_URL}")
        print("  Make sure your server is running (uv run main.py)")
        input("  Press Enter when server is ready...")
    elif choice == "2":
        BASE_URL = input("\nEnter your HuggingFace Space URL: ").strip()
        if not BASE_URL.startswith("http"):
            BASE_URL = "https://" + BASE_URL
        print(f"\n✓ Testing deployed endpoint: {BASE_URL}")
    else:
        print("Invalid choice!")
        sys.exit(1)
    
    # Run tests
    print("\n[STEP 3] Running Tests...")
    print("=" * 70)
    
    passed = 0
    failed = 0
    
    # Test 1: Health Check
    print("\nTEST 1: Health Check")
    try:
        response = requests.get(f"{BASE_URL}/healthz", timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 200:
            print("  ✓ PASS")
            passed += 1
        else:
            print("  ✗ FAIL")
            failed += 1
    except Exception as e:
        print(f"  ✗ FAIL: {str(e)}")
        failed += 1
    
    # Test 2: Valid Request
    print("\nTEST 2: Valid Quiz Request")
    payload = {
        "email": EMAIL,
        "secret": SECRET,
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    }
    try:
        response = requests.post(f"{BASE_URL}/solve", json=payload, timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 200:
            print("  ✓ PASS")
            passed += 1
        else:
            print("  ✗ FAIL")
            failed += 1
    except Exception as e:
        print(f"  ✗ FAIL: {str(e)}")
        failed += 1
    
    # Test 3: Invalid Secret
    print("\nTEST 3: Invalid Secret (expects 403)")
    payload = {
        "email": EMAIL,
        "secret": "wrong_secret",
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    }
    try:
        response = requests.post(f"{BASE_URL}/solve", json=payload, timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 403:
            print("  ✓ PASS")
            passed += 1
        else:
            print("  ✗ FAIL")
            failed += 1
    except Exception as e:
        print(f"  ✗ FAIL: {str(e)}")
        failed += 1
    
    # Test 4: Invalid JSON
    print("\nTEST 4: Invalid JSON (expects 400)")
    try:
        response = requests.post(f"{BASE_URL}/solve", data="not json", timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 400:
            print("  ✓ PASS")
            passed += 1
        else:
            print("  ✗ FAIL")
            failed += 1
    except Exception as e:
        print(f"  ✗ FAIL: {str(e)}")
        failed += 1
    
    # Test 5: Missing Field
    print("\nTEST 5: Missing URL Field (expects 400)")
    payload = {"email": EMAIL, "secret": SECRET}
    try:
        response = requests.post(f"{BASE_URL}/solve", json=payload, timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 400:
            print("  ✓ PASS")
            passed += 1
        else:
            print("  ✗ FAIL")
            failed += 1
    except Exception as e:
        print(f"  ✗ FAIL: {str(e)}")
        failed += 1
    
    # Summary
    print("\n" + "=" * 70)
    print("[RESULTS]")
    print(f"  Passed: {passed}")
    print(f"  Failed: {failed}")
    print(f"  Total:  {passed + failed}")
    
    if failed == 0:
        print("\n✓ ALL TESTS PASSED!")
    else:
        print("\n✗ SOME TESTS FAILED!")
    
    print("=" * 70)

if __name__ == "__main__":
    main()