#!/usr/bin/env python3
"""
Test script to verify backend is working on any port
"""

import requests
import time

def test_backend():
    """Test backend on different ports"""
    ports = [8000, 8001, 8002, 8003, 8004, 8005]
    
    print("🔍 Testing backend on different ports...")
    
    for port in ports:
        try:
            url = f"http://localhost:{port}"
            print(f"Testing {url}...")
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Backend found at {url}")
                print(f"   Status: {data.get('status', 'unknown')}")
                print(f"   ML Enabled: {data.get('ml_enabled', False)}")
                return url
        except requests.exceptions.RequestException:
            print(f"❌ {url} not responding")
        except Exception as e:
            print(f"❌ Error testing {url}: {e}")
    
    print("❌ No backend found on any port")
    return None

def test_mobile_app_integration():
    """Test mobile app integration"""
    print("\n📱 Testing Mobile App Integration...")
    
    backend_url = test_backend()
    if not backend_url:
        print("❌ Cannot test integration - backend not found")
        return False
    
    try:
        # Test user registration
        print("\n1. Testing user registration...")
        register_data = {
            "email": "test@example.com",
            "name": "Test User",
            "password": "testpassword",
            "role": "public"
        }
        response = requests.post(f"{backend_url}/auth/register", json=register_data, timeout=5)
        if response.status_code == 200:
            print("✅ User registration works")
            token_data = response.json()
            token = token_data["access_token"]
            
            # Test ML issue creation
            print("\n2. Testing ML issue classification...")
            headers = {"Authorization": f"Bearer {token}"}
            issue_data = {
                "title": "Broken traffic light",
                "description": "Traffic light stuck on red causing major backup",
                "location": "Main Street & 5th Avenue"
            }
            response = requests.post(f"{backend_url}/issues", json=issue_data, headers=headers, timeout=5)
            if response.status_code == 200:
                issue = response.json()
                print("✅ ML issue classification works")
                print(f"   Category: {issue['category']}")
                print(f"   Severity: {issue['severity']}")
                print(f"   Confidence: {issue['ml_confidence']}")
                print(f"   Department: {issue['recommended_department']}")
                return True
            else:
                print(f"❌ Issue creation failed: {response.status_code}")
        else:
            print(f"❌ Registration failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Integration test error: {e}")
    
    return False

def main():
    print("🚀 BACKEND FIX VERIFICATION")
    print("=" * 40)
    
    # Wait for backend to start
    print("⏳ Waiting for backend to start...")
    time.sleep(3)
    
    # Test backend
    backend_url = test_backend()
    
    if backend_url:
        print(f"\n✅ Backend is working at: {backend_url}")
        
        # Test integration
        if test_mobile_app_integration():
            print("\n🎉 MOBILE APP INTEGRATION IS WORKING!")
            print("✅ Backend: Running")
            print("✅ ML Classification: Working")
            print("✅ User Authentication: Working")
            print("✅ Issue Creation: Working")
            print("\n📱 Your mobile app is ready to use!")
            print("   - Frontend is running on port 8083")
            print("   - Backend is running on", backend_url.split(':')[-1])
            print("   - Scan the QR code to access the app")
        else:
            print("\n❌ Integration test failed")
    else:
        print("\n❌ Backend is not running")
        print("   Please start the backend manually")

if __name__ == "__main__":
    main()
