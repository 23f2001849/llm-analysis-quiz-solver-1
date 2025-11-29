#!/usr/bin/env python3
"""
Quick Test Script for LLM Analysis Quiz Solver
Run this after setting up your .env file to verify everything works
"""

import requests
import os
import sys
from dotenv import load_dotenv
import time

def colored(text, color):
    """Simple colored output"""
    colors = {
        'green': '\033[92m',
        'red': '\033[91m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'end': '\033[0m'
    }
    return f"{colors.get(color, '')}{text}{colors['end']}"

def main():
    print("=" * 70)
    print(colored("LLM Analysis Quiz Solver - Quick Test Script", 'blue'))
    print("=" * 70)
    
    # Load environment variables
    load_dotenv()
    
    EMAIL = os.getenv("EMAIL")
    SECRET = os.getenv("SECRET")
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # Check environment variables
    print("\n" + colored("[STEP 1] Checking Environment Variables...", 'yellow'))
    all_env_ok = True
    
    if EMAIL:
        print(colored(f"  ✓ EMAIL: {EMAIL}", 'green'))
    else:
        print(colored("  ✗ EMAIL: NOT SET", 'red'))
        all_env_ok = False
    
    if SECRET:
        print(colored(f"  ✓ SECRET: Set (length: {len(SECRET)})", 'green'))
    else:
        print(colored("  ✗ SECRET: NOT SET", 'red'))
        all_env_ok = False
    
    if GOOGLE_API_KEY:
        print(colored(f"  ✓ GOOGLE_API_KEY: Set (length: {len(GOOGLE_API_KEY)})", 'green'))
    else:
        print(colored("  ✗ GOOGLE_API_KEY: NOT SET", 'red'))
        all_env_ok = False
    
    if not all_env_ok:
        print(colored("\n❌ FAILED: Some environment variables are missing!", 'red'))
        print("Please create a .env file with EMAIL, SECRET, and GOOGLE_API_KEY")
        sys.exit(1)
    
    # Ask for base URL
    print("\n" + colored("[STEP 2] Select Testing Mode", 'yellow'))
    print("  1. Local testing (http://localhost:7860)")
    print("  2. HuggingFace testing (enter your Space URL)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        BASE_URL = "http://localhost:7860"
        print(colored(f"\n✓ Testing locally: {BASE_URL}", 'green'))
        print(colored("  Make sure your server is running (uv run main.py)", 'yellow'))
        input("  Press Enter when server is ready...")
    elif choice == "2":
        BASE_URL = input("\nEnter your HuggingFace Space URL (e.g., https://username-space.hf.space): ").strip()
        if not BASE_URL.startswith("http"):
            BASE_URL = "https://" + BASE_URL
        print(colored(f"\n✓ Testing deployed endpoint: {BASE_URL}", 'green'))
    else:
        print(colored("Invalid choice!", 'red'))
        sys.exit(1)
    
    # Run tests
    print("\n" + colored("[STEP 3] Running Tests...", 'yellow'))
    print("=" * 70)
    
    passed = 0
    failed = 0
    
    # Test 1: Health Check
    print("\n" + colored("TEST 1: Health Check", 'blue'))
    print(f"  URL: {BASE_URL}/healthz")
    try:
        response = requests.get(f"{BASE_URL}/healthz", timeout=10)
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        if response.status_code == 200:
            print(colored("  ✓ PASS", 'green'))
            passed += 1
        else:
            print(colored("  ✗ FAIL", 'red'))
            failed += 1
    except Exception as e:
        print(colored(f"  ✗ FAIL: {str(e)}", 'red'))
        failed += 1
    
    # Test 2: Valid Request
    print("\n" + colored("TEST 2: Valid Quiz Request (expects 200)", 'blue'))
    print(f"  URL: {BASE_URL}/solve")
    payload = {
        "email": EMAIL,
        "secret": SECRET,
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    }
    try:
        response = requests.post(f"{BASE_URL}/solve", json=payload, timeout=10)
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        if response.status_code == 200:
            print(colored("  ✓ PASS - Agent started in background", 'green'))
            passed += 1
        else:
            print(colored("  ✗ FAIL", 'red'))
            failed += 1
    except Exception as e:
        print(colored(f"  ✗ FAIL: {str(e)}", 'red'))
        failed += 1
    
    # Test 3: Invalid Secret (should return 403)
    print("\n" + colored("TEST 3: Invalid Secret (expects 403)", 'blue'))
    print(f"  URL: {BASE_URL}/solve")
    payload = {
        "email": EMAIL,
        "secret": "wrong_secret_12345",
        "url": "https://tds-llm-analysis.s-anand.net/demo"
    }
    try:
        response = requests.post(f"{BASE_URL}/solve", json=payload, timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 403:
            print(colored("  ✓ PASS", 'green'))
            passed += 1
        else:
            print(colored(f"  ✗ FAIL - Expected 403, got {response.status_code}", 'red'))
            failed += 1
    except Exception as e:
        print(colored(f"  ✗ FAIL: {str(e)}", 'red'))
        failed += 1
    
    # Test 4: Invalid JSON (should return 400)
    print("\n" + colored("TEST 4: Invalid JSON (expects 400)", 'blue'))
    print(f"  URL: {BASE_URL}/solve")
    try:
        response = requests.post(f"{BASE_URL}/solve", data="not json", timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 400:
            print(colored("  ✓ PASS", 'green'))
            passed += 1
        else:
            print(colored(f"  ✗ FAIL - Expected 400, got {response.status_code}", 'red'))
            failed += 1
    except Exception as e:
        print(colored(f"  ✗ FAIL: {str(e)}", 'red'))
        failed += 1
    
    # Test 5: Missing required field (should return 400)
    print("\n" + colored("TEST 5: Missing URL Field (expects 400)", 'blue'))
    print(f"  URL: {BASE_URL}/solve")
    payload = {
        "email": EMAIL,
        "secret": SECRET
        # Missing 'url' field
    }
    try:
        response = requests.post(f"{BASE_URL}/solve", json=payload, timeout=10)
        print(f"  Status: {response.status_code}")
        if response.status_code == 400:
            print(colored("  ✓ PASS", 'green'))
            passed += 1
        else:
            print(colored(f"  ✗ FAIL - Expected 400, got {response.status_code}", 'red'))
            failed += 1
    except Exception as e:
        print(colored(f"  ✗ FAIL: {str(e)}", 'red'))
        failed += 1
    
    # Summary
    print("\n" + "=" * 70)
    print(colored("[RESULTS]", 'yellow'))
    print(f"  Passed: {colored(str(passed), 'green')}")
    print(f"  Failed: {colored(str(failed), 'red')}")
    print(f"  Total:  {passed + failed}")
    
    if failed == 0:
        print("\n" + colored("✓ ALL TESTS PASSED! Your system is ready for evaluation!", 'green'))
        print("\nNext steps:")
        print("  1. Submit to Google Form with your endpoint URL")
        print("  2. Test with all 5 provided quiz URLs")
        print("  3. Prepare for viva")
    else:
        print("\n" + colored("✗ SOME TESTS FAILED! Please fix the issues above.", 'red'))
        print("\nCommon issues:")
        print("  - Server not running (for local testing)")
        print("  - Wrong SECRET in .env file")
        print("  - Wrong endpoint URL (for HuggingFace testing)")
        print("  - HuggingFace secrets not set correctly")
    
    print("=" * 70)

if __name__ == "__main__":
    main()
