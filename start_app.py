#!/usr/bin/env python3
"""
Complete app startup script
"""

import subprocess
import sys
import time
import os
import requests

def check_backend():
    """Check if backend is running"""
    try:
        response = requests.get("http://localhost:8000/", timeout=2)
        return response.status_code == 200
    except:
        return False

def start_backend():
    """Start the backend"""
    print("🚀 Starting FastAPI Backend...")
    
    if check_backend():
        print("✅ Backend is already running")
        return True
    
    try:
        # Start backend in background
        backend_process = subprocess.Popen([
            sys.executable, "project-bolt-sb1-1kdw7ggl/backend/simple_backend.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait for backend to start
        for i in range(10):
            time.sleep(1)
            if check_backend():
                print("✅ Backend started successfully!")
                return True
            print(f"   Waiting for backend... ({i+1}/10)")
        
        print("❌ Backend failed to start")
        return False
        
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return False

def test_endpoints():
    """Test key endpoints"""
    print("\n🧪 Testing Backend Endpoints...")
    
    endpoints = [
        ("GET", "/", "Health Check"),
        ("POST", "/auth/login", "Login"),
        ("GET", "/dashboard/stats", "Dashboard Stats"),
        ("GET", "/issues", "Issues"),
    ]
    
    for method, endpoint, name in endpoints:
        try:
            if method == "GET":
                response = requests.get(f"http://localhost:8000{endpoint}", timeout=3)
            elif method == "POST" and endpoint == "/auth/login":
                response = requests.post(f"http://localhost:8000{endpoint}", 
                    json={
                        "email": "admin@city.gov",
                        "password": "password123", 
                        "role": "municipal",
                        "municipal_id": "MUN-2024-001"
                    }, timeout=3)
            
            if response.status_code == 200:
                print(f"✅ {name}: OK")
            else:
                print(f"❌ {name}: Status {response.status_code}")
        except Exception as e:
            print(f"❌ {name}: Error - {e}")

def main():
    print("🎯 Starting Civic Issues Management App")
    print("=" * 50)
    
    # Start backend
    if not start_backend():
        print("❌ Failed to start backend. Exiting.")
        return
    
    # Test endpoints
    test_endpoints()
    
    print("\n" + "=" * 50)
    print("🎉 App is ready!")
    print("📱 Frontend: Scan QR code in Expo terminal")
    print("🔗 Backend: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("\n🔑 Test Credentials:")
    print("   Municipal Admin: admin@city.gov / password123 / MUN-2024-001")
    print("   Volunteer: volunteer@example.com / password123")
    print("   Public User: citizen@example.com / password123")
    print("\n💡 If you see 'Network request failed' errors:")
    print("   1. The app will use fallback authentication")
    print("   2. All features will work offline")
    print("   3. Data will be stored locally")

if __name__ == "__main__":
    main()
