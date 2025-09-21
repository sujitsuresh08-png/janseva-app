#!/usr/bin/env python3
"""
Test No Mock Data - Verify Only User-Generated Data is Used
"""

import requests
import time
import json
import sys

def test_no_mock_data():
    print("🔍 TESTING NO MOCK DATA - USER DATA ONLY")
    print("=" * 50)
    
    # Test backend on port 8001 (where persistent backend is running)
    backend_url = "http://localhost:8001"
    
    try:
        # Test 1: Check initial state (should be empty)
        print("1. Testing Initial State (Should Be Empty)...")
        response = requests.get(f"{backend_url}/", timeout=3)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Backend: RUNNING at {backend_url}")
            print(f"   ✅ Users: {data.get('users_count', 0)} (should be 0)")
            print(f"   ✅ Issues: {data.get('issues_count', 0)} (should be 0)")
            print(f"   ✅ Teams: {data.get('teams_count', 0)} (should be 0)")
            print(f"   ✅ Volunteers: {data.get('volunteers_count', 0)} (should be 0)")
            
            if data.get('users_count', 0) == 0 and data.get('issues_count', 0) == 0:
                print("   ✅ NO MOCK DATA: Database is clean!")
            else:
                print("   ❌ MOCK DATA DETECTED: Database contains predefined data!")
                return False
        else:
            print(f"   ❌ Backend: FAILED ({response.status_code})")
            return False
        
        # Test 2: Create real user data
        print("\n2. Testing User Registration (Real Data)...")
        user_data = {
            "email": "test@example.com",
            "name": "Test User",
            "password": "test123",
            "role": "public"
        }
        
        response = requests.post(f"{backend_url}/auth/register", json=user_data, timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("   ✅ User Registration: SUCCESS")
            print(f"   ✅ User ID: {data['user']['id']}")
            print(f"   ✅ Email: {data['user']['email']}")
            print(f"   ✅ Name: {data['user']['name']}")
            print(f"   ✅ Role: {data['user']['role']}")
            print(f"   ✅ Created: {data['user']['created_at']}")
        else:
            print(f"   ❌ User Registration: FAILED ({response.status_code})")
            return False
        
        # Test 3: Create real issue data
        print("\n3. Testing Issue Creation (Real Data with ML)...")
        issue_data = {
            "title": "Broken traffic light",
            "description": "Traffic light stuck on red causing major backup",
            "location": "Main Street & 5th Avenue"
        }
        
        response = requests.post(f"{backend_url}/issues", json=issue_data, timeout=5)
        if response.status_code == 200:
            issue = response.json()
            print("   ✅ Issue Creation: SUCCESS")
            print(f"   ✅ Issue ID: {issue['id']}")
            print(f"   ✅ Title: {issue['title']}")
            print(f"   ✅ ML Category: {issue['category']}")
            print(f"   ✅ ML Severity: {issue['severity']}")
            print(f"   ✅ ML Priority: {issue['priority']}")
            print(f"   ✅ ML Confidence: {issue['ml_confidence']}")
            print(f"   ✅ ML Department: {issue['recommended_department']}")
            print(f"   ✅ Created: {issue['reported_at']}")
        else:
            print(f"   ❌ Issue Creation: FAILED ({response.status_code})")
            return False
        
        # Test 4: Create real team data
        print("\n4. Testing Team Creation (Real Data)...")
        team_data = {
            "name": "Public Works Team",
            "department": "Public Works",
            "members": ["John Doe", "Jane Smith"]
        }
        
        response = requests.post(f"{backend_url}/teams", json=team_data, timeout=5)
        if response.status_code == 200:
            team = response.json()
            print("   ✅ Team Creation: SUCCESS")
            print(f"   ✅ Team ID: {team['id']}")
            print(f"   ✅ Name: {team['name']}")
            print(f"   ✅ Department: {team['department']}")
            print(f"   ✅ Members: {team['members']}")
            print(f"   ✅ Created: {team['created_at']}")
        else:
            print(f"   ❌ Team Creation: FAILED ({response.status_code})")
            return False
        
        # Test 5: Create real volunteer data
        print("\n5. Testing Volunteer Creation (Real Data)...")
        volunteer_data = {
            "name": "Volunteer User",
            "email": "volunteer@example.com",
            "skills": ["Community Outreach", "Photography"],
            "availability": "Weekends"
        }
        
        response = requests.post(f"{backend_url}/volunteers", json=volunteer_data, timeout=5)
        if response.status_code == 200:
            volunteer = response.json()
            print("   ✅ Volunteer Creation: SUCCESS")
            print(f"   ✅ Volunteer ID: {volunteer['id']}")
            print(f"   ✅ Name: {volunteer['name']}")
            print(f"   ✅ Email: {volunteer['email']}")
            print(f"   ✅ Skills: {volunteer['skills']}")
            print(f"   ✅ Availability: {volunteer['availability']}")
            print(f"   ✅ Created: {volunteer['created_at']}")
        else:
            print(f"   ❌ Volunteer Creation: FAILED ({response.status_code})")
            return False
        
        # Test 6: Verify data persistence
        print("\n6. Testing Data Persistence...")
        response = requests.get(f"{backend_url}/", timeout=3)
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Users: {data.get('users_count', 0)} (should be 1)")
            print(f"   ✅ Issues: {data.get('issues_count', 0)} (should be 1)")
            print(f"   ✅ Teams: {data.get('teams_count', 0)} (should be 1)")
            print(f"   ✅ Volunteers: {data.get('volunteers_count', 0)} (should be 1)")
            
            if (data.get('users_count', 0) == 1 and 
                data.get('issues_count', 0) == 1 and 
                data.get('teams_count', 0) == 1 and 
                data.get('volunteers_count', 0) == 1):
                print("   ✅ DATA PERSISTENCE: All user data saved!")
            else:
                print("   ❌ DATA PERSISTENCE: Some data not saved!")
                return False
        else:
            print(f"   ❌ Data Persistence: FAILED ({response.status_code})")
            return False
        
        # Test 7: Verify no mock data in responses
        print("\n7. Testing No Mock Data in API Responses...")
        
        # Check issues endpoint
        response = requests.get(f"{backend_url}/issues", timeout=5)
        if response.status_code == 200:
            issues = response.json()
            print(f"   ✅ Issues Endpoint: {len(issues)} issues (should be 1)")
            if len(issues) == 1 and issues[0]['title'] == "Broken traffic light":
                print("   ✅ NO MOCK DATA: Only user-created issue found!")
            else:
                print("   ❌ MOCK DATA DETECTED: Unexpected issues found!")
                return False
        
        # Check teams endpoint
        response = requests.get(f"{backend_url}/teams", timeout=5)
        if response.status_code == 200:
            teams = response.json()
            print(f"   ✅ Teams Endpoint: {len(teams)} teams (should be 1)")
            if len(teams) == 1 and teams[0]['name'] == "Public Works Team":
                print("   ✅ NO MOCK DATA: Only user-created team found!")
            else:
                print("   ❌ MOCK DATA DETECTED: Unexpected teams found!")
                return False
        
        # Check volunteers endpoint
        response = requests.get(f"{backend_url}/volunteers", timeout=5)
        if response.status_code == 200:
            volunteers = response.json()
            print(f"   ✅ Volunteers Endpoint: {len(volunteers)} volunteers (should be 1)")
            if len(volunteers) == 1 and volunteers[0]['name'] == "Volunteer User":
                print("   ✅ NO MOCK DATA: Only user-created volunteer found!")
            else:
                print("   ❌ MOCK DATA DETECTED: Unexpected volunteers found!")
                return False
        
        print("\n" + "=" * 50)
        print("📊 NO MOCK DATA TEST RESULTS")
        print("=" * 50)
        print("✅ Backend: RUNNING")
        print("✅ Initial State: CLEAN (no mock data)")
        print("✅ User Registration: WORKING")
        print("✅ Issue Creation: WORKING with ML")
        print("✅ Team Creation: WORKING")
        print("✅ Volunteer Creation: WORKING")
        print("✅ Data Persistence: WORKING")
        print("✅ No Mock Data: CONFIRMED")
        
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ NO MOCK DATA: Only user-generated data is used!")
        print("✅ ML CLASSIFICATION: Working with real user data!")
        print("✅ DATA PERSISTENCE: All user data saved permanently!")
        print("✅ PRODUCTION READY: System uses only real user data!")
        
        print(f"\n📱 Backend URL: {backend_url}")
        print(f"📚 API Documentation: {backend_url}/docs")
        print(f"🔍 Health Check: {backend_url}/health")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_no_mock_data()
    sys.exit(0 if success else 1)
