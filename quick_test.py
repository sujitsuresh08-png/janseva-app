#!/usr/bin/env python3
"""
Quick test to verify ML backend is working
"""

import requests
import json

def quick_test():
    try:
        print("Testing ML Backend...")
        
        # Test basic connectivity
        response = requests.get("http://localhost:8000/", timeout=3)
        if response.status_code == 200:
            print("✓ ML Backend is running!")
            print(f"Response: {response.json()}")
            
            # Test registration
            register_data = {
                "email": "test@example.com",
                "name": "Test User", 
                "password": "test123",
                "role": "public"
            }
            
            response = requests.post("http://localhost:8000/auth/register", json=register_data, timeout=5)
            if response.status_code == 200:
                print("✓ User registration works!")
                token_data = response.json()
                token = token_data["access_token"]
                
                # Test ML issue creation
                headers = {"Authorization": f"Bearer {token}"}
                issue_data = {
                    "title": "Broken traffic light",
                    "description": "Traffic light stuck on red causing major backup",
                    "location": "Main Street & 5th Ave"
                }
                
                response = requests.post("http://localhost:8000/issues", json=issue_data, headers=headers, timeout=5)
                if response.status_code == 200:
                    print("✓ ML Issue classification works!")
                    issue = response.json()
                    print(f"  Category: {issue['category']}")
                    print(f"  Severity: {issue['severity']}")
                    print(f"  Confidence: {issue['ml_confidence']}")
                    print(f"  Department: {issue['recommended_department']}")
                    print("\n🎉 ML Backend is working correctly!")
                    return True
                else:
                    print(f"✗ Issue creation failed: {response.status_code}")
            else:
                print(f"✗ Registration failed: {response.status_code}")
        else:
            print(f"✗ Backend not responding: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("✗ ML Backend is not running")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    return False

if __name__ == "__main__":
    quick_test()
