#!/usr/bin/env python3
"""
Simple script to check if ML backend is working
"""

import requests
import json
import sys

def check_ml_backend():
    """Check if ML backend is running and working"""
    print("=== Checking ML Backend Status ===")
    
    try:
        # Test 1: Basic connectivity
        print("1. Testing basic connectivity...")
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("✓ ML Backend is running")
            print(f"   Response: {response.json()}")
        else:
            print(f"✗ ML Backend returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("✗ ML Backend is not running - connection refused")
        return False
    except requests.exceptions.Timeout:
        print("✗ ML Backend is not responding - timeout")
        return False
    except Exception as e:
        print(f"✗ Error connecting to ML Backend: {e}")
        return False
    
    try:
        # Test 2: Check API documentation
        print("\n2. Testing API documentation...")
        response = requests.get("http://localhost:8000/docs", timeout=5)
        if response.status_code == 200:
            print("✓ API documentation is accessible")
        else:
            print(f"✗ API documentation returned status {response.status_code}")
            
    except Exception as e:
        print(f"✗ Error accessing API docs: {e}")
    
    try:
        # Test 3: Test user registration
        print("\n3. Testing user registration...")
        register_data = {
            "email": "test@example.com",
            "name": "Test User",
            "password": "testpassword",
            "role": "public"
        }
        response = requests.post("http://localhost:8000/auth/register", json=register_data, timeout=5)
        if response.status_code == 200:
            print("✓ User registration is working")
            token_data = response.json()
            token = token_data.get("access_token")
            if token:
                print("✓ JWT token generated successfully")
            else:
                print("✗ JWT token not generated")
                return False
        else:
            print(f"✗ User registration failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"✗ Error testing registration: {e}")
        return False
    
    try:
        # Test 4: Test ML issue creation
        print("\n4. Testing ML issue classification...")
        headers = {"Authorization": f"Bearer {token}"}
        issue_data = {
            "title": "Broken traffic light",
            "description": "The traffic light at Main and 5th is stuck on red, causing major traffic backup",
            "location": "Main Street & 5th Avenue"
        }
        response = requests.post("http://localhost:8000/issues", json=issue_data, headers=headers, timeout=10)
        if response.status_code == 200:
            print("✓ ML issue classification is working")
            issue = response.json()
            print(f"   ML Predicted Category: {issue.get('category', 'N/A')}")
            print(f"   ML Predicted Severity: {issue.get('severity', 'N/A')}")
            print(f"   ML Confidence: {issue.get('ml_confidence', 'N/A')}")
            print(f"   Estimated Resolution Time: {issue.get('estimated_resolution_time', 'N/A')}")
            print(f"   Recommended Department: {issue.get('recommended_department', 'N/A')}")
        else:
            print(f"✗ ML issue classification failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"✗ Error testing ML classification: {e}")
        return False
    
    try:
        # Test 5: Test dashboard stats with ML metrics
        print("\n5. Testing ML dashboard metrics...")
        response = requests.get("http://localhost:8000/dashboard/stats", headers=headers, timeout=5)
        if response.status_code == 200:
            print("✓ ML dashboard metrics are working")
            stats = response.json()
            print(f"   ML Accuracy: {stats.get('ml_accuracy', 'N/A')}")
            print(f"   ML Training Samples: {stats.get('ml_training_samples', 'N/A')}")
        else:
            print(f"✗ ML dashboard metrics failed: {response.status_code}")
            
    except Exception as e:
        print(f"✗ Error testing dashboard metrics: {e}")
    
    print("\n=== ML Backend Status Check Complete ===")
    return True

if __name__ == "__main__":
    success = check_ml_backend()
    if success:
        print("\n🎉 ML Backend is working correctly!")
        sys.exit(0)
    else:
        print("\n❌ ML Backend has issues!")
        sys.exit(1)
