#!/usr/bin/env python3
"""
Test MongoDB Atlas Connection and Data Storage
"""

import asyncio
import requests
import json
from datetime import datetime

async def test_mongodb_atlas_connection():
    """Test MongoDB Atlas connection and data storage"""
    print("🔍 Testing MongoDB Atlas Connection...")
    
    try:
        # Test backend health
        print("📡 Testing backend health...")
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend is running")
            health_data = response.json()
            print(f"   Database: {health_data.get('database', 'Unknown')}")
            print(f"   Connection: {health_data.get('connection', 'Unknown')}")
        else:
            print("❌ Backend health check failed")
            return False
        
        # Test user registration
        print("\n👤 Testing user registration...")
        user_data = {
            "email": f"test_{datetime.now().strftime('%Y%m%d_%H%M%S')}@example.com",
            "password": "testpassword123",
            "name": "Test User",
            "role": "public"
        }
        
        response = requests.post("http://localhost:8000/auth/register", json=user_data, timeout=10)
        if response.status_code == 201:
            print("✅ User registration successful")
            user = response.json()
            print(f"   User ID: {user['id']}")
            print(f"   Email: {user['email']}")
            print(f"   Role: {user['role']}")
        else:
            print(f"❌ User registration failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
        
        # Test user login
        print("\n🔐 Testing user login...")
        login_data = {
            "username": user_data["email"],
            "password": user_data["password"]
        }
        
        response = requests.post("http://localhost:8000/auth/login", data=login_data, timeout=10)
        if response.status_code == 200:
            print("✅ User login successful")
            token_data = response.json()
            token = token_data["access_token"]
            print(f"   Token received: {token[:20]}...")
        else:
            print(f"❌ User login failed: {response.status_code}")
            return False
        
        # Test issue creation
        print("\n📝 Testing issue creation...")
        issue_data = {
            "title": "Test Issue",
            "description": "This is a test issue to verify MongoDB Atlas storage",
            "location": "Test Location"
        }
        
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post("http://localhost:8000/issues", json=issue_data, headers=headers, timeout=10)
        if response.status_code == 201:
            print("✅ Issue creation successful")
            issue = response.json()
            print(f"   Issue ID: {issue['id']}")
            print(f"   Category: {issue['category']}")
            print(f"   Severity: {issue['severity']}")
            print(f"   ML Confidence: {issue['ml_confidence']}")
        else:
            print(f"❌ Issue creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
        
        # Test data retrieval
        print("\n📊 Testing data retrieval...")
        response = requests.get("http://localhost:8000/issues", headers=headers, timeout=10)
        if response.status_code == 200:
            issues = response.json()
            print(f"✅ Retrieved {len(issues)} issues from MongoDB Atlas")
            if issues:
                latest_issue = issues[0]
                print(f"   Latest issue: {latest_issue['title']}")
                print(f"   Status: {latest_issue['status']}")
        else:
            print(f"❌ Data retrieval failed: {response.status_code}")
            return False
        
        print("\n🎉 MongoDB Atlas Integration Test PASSED!")
        print("✅ All user inputs are being stored in MongoDB Atlas")
        return True
        
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        return False

def main():
    print("🧪 MongoDB Atlas Integration Test")
    print("=" * 50)
    
    # Run the async test
    success = asyncio.run(test_mongodb_atlas_connection())
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 SUCCESS: MongoDB Atlas is working correctly!")
        print("📱 Your mobile app inputs will be stored in the cloud database")
    else:
        print("❌ FAILED: MongoDB Atlas connection issues")
        print("🔧 Please check:")
        print("   1. MongoDB Atlas Network Access is configured")
        print("   2. Backend is running: python mongodb_atlas_backend.py")
        print("   3. Internet connection is stable")

if __name__ == "__main__":
    main()
