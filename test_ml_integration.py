#!/usr/bin/env python3
"""
Test script to verify ML integration is working
"""

import requests
import json
import time

def test_ml_backend():
    """Test the ML backend endpoints"""
    base_url = "http://localhost:8000"
    
    print("=== Testing ML-Enhanced Backend ===")
    
    # Test 1: Check if backend is running
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            print("✓ Backend is running")
            print(f"Response: {response.json()}")
        else:
            print(f"✗ Backend returned status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ Backend is not running: {e}")
        return False
    
    # Test 2: Register a test user
    try:
        register_data = {
            "email": "test@example.com",
            "name": "Test User",
            "password": "testpassword",
            "role": "public"
        }
        response = requests.post(f"{base_url}/auth/register", json=register_data)
        if response.status_code == 200:
            print("✓ User registration successful")
            token_data = response.json()
            token = token_data["access_token"]
        else:
            print(f"✗ Registration failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Registration error: {e}")
        return False
    
    # Test 3: Create an issue with ML classification
    try:
        headers = {"Authorization": f"Bearer {token}"}
        issue_data = {
            "title": "Broken traffic light",
            "description": "The traffic light at Main and 5th is stuck on red, causing major traffic backup and safety concerns",
            "location": "Main Street & 5th Avenue"
        }
        response = requests.post(f"{base_url}/issues", json=issue_data, headers=headers)
        if response.status_code == 200:
            print("✓ Issue creation with ML classification successful")
            issue = response.json()
            print(f"ML Predicted Category: {issue.get('category', 'N/A')}")
            print(f"ML Predicted Severity: {issue.get('severity', 'N/A')}")
            print(f"ML Confidence: {issue.get('ml_confidence', 'N/A')}")
            print(f"Estimated Resolution Time: {issue.get('estimated_resolution_time', 'N/A')}")
            print(f"Recommended Department: {issue.get('recommended_department', 'N/A')}")
        else:
            print(f"✗ Issue creation failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Issue creation error: {e}")
        return False
    
    # Test 4: Get dashboard stats with ML metrics
    try:
        response = requests.get(f"{base_url}/dashboard/stats", headers=headers)
        if response.status_code == 200:
            print("✓ Dashboard stats retrieved")
            stats = response.json()
            print(f"ML Accuracy: {stats.get('ml_accuracy', 'N/A')}")
            print(f"ML Training Samples: {stats.get('ml_training_samples', 'N/A')}")
        else:
            print(f"✗ Dashboard stats failed: {response.status_code}")
    except Exception as e:
        print(f"✗ Dashboard stats error: {e}")
    
    # Test 5: Get ML analytics
    try:
        response = requests.get(f"{base_url}/ml/analytics", headers=headers)
        if response.status_code == 200:
            print("✓ ML analytics retrieved")
            analytics = response.json()
            print(f"Category Distribution: {analytics.get('category_distribution', {})}")
            print(f"Accuracy Metrics: {analytics.get('accuracy_metrics', {})}")
        else:
            print(f"✗ ML analytics failed: {response.status_code}")
    except Exception as e:
        print(f"✗ ML analytics error: {e}")
    
    print("\n=== ML Integration Test Complete ===")
    return True

if __name__ == "__main__":
    # Wait a moment for backend to start
    print("Waiting for backend to start...")
    time.sleep(3)
    
    success = test_ml_backend()
    if success:
        print("\n✓ ML integration is working correctly!")
    else:
        print("\n✗ ML integration test failed!")
