#!/usr/bin/env python3
"""
Test the working backend
"""

import requests
import time

def test_backend():
    """Test backend on different ports"""
    ports = [8000, 8001, 8002, 8003, 8004, 8005, 8006, 8007, 8008, 8009]
    
    print("🔍 Testing Working Backend...")
    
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
                print(f"   Message: {data.get('message', 'No message')}")
                return url
        except requests.exceptions.RequestException:
            print(f"❌ {url} not responding")
        except Exception as e:
            print(f"❌ Error testing {url}: {e}")
    
    print("❌ No backend found on any port")
    return None

def test_ml_classification(backend_url):
    """Test ML classification"""
    print(f"\n🤖 Testing ML Classification at {backend_url}...")
    
    try:
        # Test issue creation
        issue_data = {
            "title": "Broken traffic light",
            "description": "Traffic light stuck on red causing major backup and safety concerns",
            "location": "Main Street & 5th Avenue"
        }
        
        response = requests.post(f"{backend_url}/issues", json=issue_data, timeout=5)
        if response.status_code == 200:
            issue = response.json()
            print("✅ ML Classification working!")
            print(f"   Category: {issue['category']}")
            print(f"   Severity: {issue['severity']}")
            print(f"   Priority: {issue['priority']}")
            print(f"   Confidence: {issue['ml_confidence']}")
            print(f"   Department: {issue['recommended_department']}")
            print(f"   Resolution Time: {issue['estimated_resolution_time']}")
            return True
        else:
            print(f"❌ Issue creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ ML test error: {e}")
    
    return False

def test_api_docs(backend_url):
    """Test API documentation"""
    print(f"\n📚 Testing API Documentation at {backend_url}...")
    
    try:
        response = requests.get(f"{backend_url}/docs", timeout=5)
        if response.status_code == 200:
            print("✅ API Documentation accessible")
            return True
        else:
            print(f"❌ API docs failed: {response.status_code}")
    except Exception as e:
        print(f"❌ API docs error: {e}")
    
    return False

def main():
    print("🚀 TESTING WORKING BACKEND")
    print("=" * 40)
    
    # Wait for backend to start
    print("⏳ Waiting for backend to start...")
    time.sleep(3)
    
    # Test backend
    backend_url = test_backend()
    
    if backend_url:
        print(f"\n✅ Backend is working at: {backend_url}")
        
        # Test ML classification
        ml_working = test_ml_classification(backend_url)
        
        # Test API docs
        docs_working = test_api_docs(backend_url)
        
        print(f"\n📊 TEST RESULTS:")
        print(f"✅ Backend: WORKING")
        print(f"{'✅' if ml_working else '❌'} ML Classification: {'WORKING' if ml_working else 'FAILED'}")
        print(f"{'✅' if docs_working else '❌'} API Documentation: {'WORKING' if docs_working else 'FAILED'}")
        
        if ml_working and docs_working:
            print(f"\n🎉 EVERYTHING IS WORKING!")
            print(f"📱 Your mobile app can now connect to: {backend_url}")
            print(f"📚 API Documentation: {backend_url}/docs")
            print(f"🔍 Health Check: {backend_url}/health")
        else:
            print(f"\n⚠️ Some features not working, but backend is running")
    else:
        print(f"\n❌ Backend is not running")
        print("Please start the backend manually:")
        print("cd project-bolt-sb1-1kdw7ggl/backend")
        print("python working_backend.py")

if __name__ == "__main__":
    main()
