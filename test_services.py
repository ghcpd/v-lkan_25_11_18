#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script to verify services are running.
"""

import requests
import sys
import io

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def test_api_service():
    """Test the Entity/Relation Extraction API."""
    try:
        # Health check
        response = requests.get('http://127.0.0.1:5001/health', timeout=2)
        if response.status_code == 200:
            print("✅ Entity/Relation Extraction API: Running")
            print(f"   Health: {response.json()}")
            
            # Test extraction
            test_text = "John Smith works for Acme Corporation located in New York, NY."
            response = requests.post('http://127.0.0.1:5001/api/extract',
                                    json={'text': test_text},
                                    timeout=5)
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Extraction test: Found {len(result['entities'])} entities, {len(result['relations'])} relations")
                return True
            else:
                print(f"   ❌ Extraction test failed: {response.status_code}")
                return False
        else:
            print(f"❌ Entity/Relation Extraction API: Not responding ({response.status_code})")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Entity/Relation Extraction API: Not running ({e})")
        return False

def test_quote_generator():
    """Test the Quote Generator web app."""
    try:
        response = requests.get('http://127.0.0.1:8080/index.html', timeout=2)
        if response.status_code == 200:
            print("✅ Quote Generator: Running")
            print(f"   Status: {response.status_code}")
            return True
        else:
            print(f"❌ Quote Generator: Not responding ({response.status_code})")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Quote Generator: Not running ({e})")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("Service Status Check")
    print("=" * 60)
    print()
    
    api_ok = test_api_service()
    print()
    quote_ok = test_quote_generator()
    
    print()
    print("=" * 60)
    if api_ok and quote_ok:
        print("✅ All services are running!")
        print()
        print("Access URLs:")
        print("  - Entity/Relation Extraction API: http://127.0.0.1:5001")
        print("  - Quote Generator: http://127.0.0.1:8080/index.html")
        sys.exit(0)
    else:
        print("❌ Some services are not running")
        sys.exit(1)

