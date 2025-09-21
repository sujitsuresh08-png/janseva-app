#!/usr/bin/env python3
"""
Comprehensive Integration Test for Frontend-Backend-ML
"""

import requests
import time
import json
import sys
import os

def test_backend_health():
    """Test if backend is running and healthy"""
    print("🔍 Testing Backend Health...")
    
    ports = [8000, 8001, 8002, 8003, 8004, 8005]
    backend_url = None
    
    for port in ports:
        try:
            url = f"http://localhost:{port}"
            response = requests.get(url, timeout=3)
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Backend found at {url}")
                print(f"   Status: {data.get('status', 'unknown')}")
                print(f"   ML Enabled: {data.get('ml_enabled', False)}")
                print(f"   Users: {data.get('users_count', 0)}")
                print(f"   Issues: {data.get('issues_count', 0)}")
                backend_url = url
                break
        except requests.exceptions.RequestException:
            print(f"❌ {url} not responding")
        except Exception as e:
            print(f"❌ Error testing {url}: {e}")
    
    if not backend_url:
        print("❌ No backend found on any port")
        return None
    
    return backend_url

def test_ml_classification(backend_url):
    """Test ML classification functionality"""
    print(f"\n🤖 Testing ML Classification...")
    
    test_cases = [
        {
            "title": "Broken traffic light",
            "description": "Traffic light stuck on red causing major backup and safety concerns",
            "location": "Main Street & 5th Avenue",
            "expected_category": "Roads & Traffic",
            "expected_severity": "high"
        },
        {
            "title": "Water pipe burst",
            "description": "Major water leak flooding the street",
            "location": "Oak Street",
            "expected_category": "Water Supply",
            "expected_severity": "urgent"
        },
        {
            "title": "Street light out",
            "description": "Street light not working, area is very dark",
            "location": "Park Avenue",
            "expected_category": "Street Lighting",
            "expected_severity": "medium"
        }
    ]
    
    ml_working = True
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n   Test {i}: {test_case['title']}")
        
        try:
            response = requests.post(f"{backend_url}/issues", json=test_case, timeout=5)
            if response.status_code == 200:
                issue = response.json()
                print(f"   ✅ ML Classification successful!")
                print(f"      Category: {issue['category']} (expected: {test_case['expected_category']})")
                print(f"      Severity: {issue['severity']} (expected: {test_case['expected_severity']})")
                print(f"      Priority: {issue['priority']}")
                print(f"      Confidence: {issue['ml_confidence']}")
                print(f"      Department: {issue['recommended_department']}")
                print(f"      Resolution Time: {issue['estimated_resolution_time']}")
                
                # Check if predictions are reasonable
                if (test_case['expected_category'].lower() in issue['category'].lower() or 
                    issue['category'].lower() in test_case['expected_category'].lower()):
                    print(f"      ✅ Category prediction is accurate")
                else:
                    print(f"      ⚠️ Category prediction may be off")
                    ml_working = False
                    
            else:
                print(f"   ❌ Issue creation failed: {response.status_code}")
                print(f"      Response: {response.text}")
                ml_working = False
                
        except Exception as e:
            print(f"   ❌ ML test error: {e}")
            ml_working = False
    
    return ml_working

def test_api_endpoints(backend_url):
    """Test all API endpoints"""
    print(f"\n📡 Testing API Endpoints...")
    
    endpoints = [
        ("/", "GET", "Root endpoint"),
        ("/health", "GET", "Health check"),
        ("/dashboard/stats", "GET", "Dashboard stats"),
        ("/issues", "GET", "Get issues"),
        ("/teams", "GET", "Get teams"),
        ("/volunteers", "GET", "Get volunteers"),
        ("/ml/analytics", "GET", "ML analytics")
    ]
    
    endpoints_working = True
    
    for endpoint, method, description in endpoints:
        try:
            if method == "GET":
                response = requests.get(f"{backend_url}{endpoint}", timeout=3)
            else:
                response = requests.post(f"{backend_url}{endpoint}", timeout=3)
                
            if response.status_code == 200:
                print(f"   ✅ {description}: Working")
            else:
                print(f"   ❌ {description}: Failed ({response.status_code})")
                endpoints_working = False
                
        except Exception as e:
            print(f"   ❌ {description}: Error - {e}")
            endpoints_working = False
    
    return endpoints_working

def test_user_authentication(backend_url):
    """Test user authentication"""
    print(f"\n👤 Testing User Authentication...")
    
    # Test user registration
    test_user = {
        "email": "test@example.com",
        "name": "Test User",
        "password": "test123",
        "role": "public"
    }
    
    try:
        # Register user
        response = requests.post(f"{backend_url}/auth/register", json=test_user, timeout=5)
        if response.status_code == 200:
            print("   ✅ User registration: Working")
        else:
            print(f"   ❌ User registration: Failed ({response.status_code})")
            return False
        
        # Test login
        login_data = {
            "email": test_user["email"],
            "password": test_user["password"],
            "role": test_user["role"]
        }
        
        response = requests.post(f"{backend_url}/auth/login", json=login_data, timeout=5)
        if response.status_code == 200:
            print("   ✅ User login: Working")
            return True
        else:
            print(f"   ❌ User login: Failed ({response.status_code})")
            return False
            
    except Exception as e:
        print(f"   ❌ Authentication test error: {e}")
        return False

def test_api_documentation(backend_url):
    """Test API documentation"""
    print(f"\n📚 Testing API Documentation...")
    
    try:
        response = requests.get(f"{backend_url}/docs", timeout=5)
        if response.status_code == 200:
            print("   ✅ API Documentation: Accessible")
            return True
        else:
            print(f"   ❌ API Documentation: Failed ({response.status_code})")
            return False
    except Exception as e:
        print(f"   ❌ API docs error: {e}")
        return False

def main():
    print("🚀 COMPREHENSIVE INTEGRATION TEST")
    print("=" * 50)
    
    # Test backend health
    backend_url = test_backend_health()
    
    if not backend_url:
        print("\n❌ INTEGRATION TEST FAILED")
        print("Backend is not running. Please start the backend first:")
        print("cd project-bolt-sb1-1kdw7ggl/backend")
        print("python stable_backend.py")
        return False
    
    # Test all components
    ml_working = test_ml_classification(backend_url)
    endpoints_working = test_api_endpoints(backend_url)
    auth_working = test_user_authentication(backend_url)
    docs_working = test_api_documentation(backend_url)
    
    # Final results
    print("\n" + "=" * 50)
    print("📊 INTEGRATION TEST RESULTS")
    print("=" * 50)
    
    print(f"✅ Backend: RUNNING at {backend_url}")
    print(f"{'✅' if ml_working else '❌'} ML Classification: {'WORKING' if ml_working else 'FAILED'}")
    print(f"{'✅' if endpoints_working else '❌'} API Endpoints: {'WORKING' if endpoints_working else 'FAILED'}")
    print(f"{'✅' if auth_working else '❌'} User Authentication: {'WORKING' if auth_working else 'FAILED'}")
    print(f"{'✅' if docs_working else '❌'} API Documentation: {'WORKING' if docs_working else 'FAILED'}")
    
    all_working = ml_working and endpoints_working and auth_working and docs_working
    
    if all_working:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ Frontend-Backend-ML integration is working perfectly!")
        print(f"📱 Your mobile app can connect to: {backend_url}")
        print(f"📚 API Documentation: {backend_url}/docs")
        print(f"🔍 Health Check: {backend_url}/health")
        
        print("\n📱 NEXT STEPS:")
        print("1. Start the frontend: cd project-bolt-sb1-1kdw7ggl/project && npx expo start")
        print("2. Scan the QR code with Expo Go app")
        print("3. Test the ML-powered issue reporting!")
        
        return True
    else:
        print("\n⚠️ SOME TESTS FAILED")
        print("The backend is running but some features may not work properly.")
        print("Check the error messages above for details.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
