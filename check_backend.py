#!/usr/bin/env python3
"""
Check if backend is running and show status
"""

import requests
import time

def check_backend_status():
    ports_to_check = [8000, 8001, 8002, 8003, 8004, 8005]
    
    print("🔍 Checking Backend Status...")
    print("=" * 40)
    
    for port in ports_to_check:
        try:
            response = requests.get(f"http://localhost:{port}/", timeout=2)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Backend is running on port {port}")
                print(f"   URL: http://localhost:{port}")
                print(f"   Message: {data.get('message', 'N/A')}")
                print(f"   API Docs: http://localhost:{port}/docs")
                return port
        except:
            continue
    
    print("❌ Backend is not running on any port")
    print("   Please start the backend with: python simple_backend.py")
    return None

def test_login(port):
    """Test login endpoint"""
    print(f"\n🧪 Testing Login on port {port}...")
    
    login_data = {
        "email": "admin@city.gov",
        "password": "password123",
        "role": "municipal",
        "municipal_id": "MUN-2024-001"
    }
    
    try:
        response = requests.post(f"http://localhost:{port}/auth/login", json=login_data, timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Login test successful")
            print(f"   User: {data.get('user', {}).get('name', 'N/A')}")
            print(f"   Token: {data.get('access_token', 'N/A')[:20]}...")
            return True
        else:
            print(f"❌ Login test failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Login test error: {e}")
        return False

if __name__ == "__main__":
    port = check_backend_status()
    
    if port:
        test_login(port)
        print(f"\n🎉 Backend is ready!")
        print(f"📱 Frontend should connect to: http://localhost:{port}")
    else:
        print("\n💡 To start the backend:")
        print("   cd project-bolt-sb1-1kdw7ggl/backend")
        print("   python simple_backend.py")
