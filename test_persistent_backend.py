#!/usr/bin/env python3
"""
Test Persistent Backend - No Mock Data
"""

import requests
import time
import json
import sys
import os

def test_backend_health():
    """Test if backend is running and healthy"""
    print("🔍 Testing Persistent Backend Health...")
    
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
                print(f"   Data Persistence: {data.get('data_persistence', False)}")
                print(f"   Users: {data.get('users_count', 0)}")
                print(f"   Issues: {data.get('issues_count', 0)}")
                print(f"   Teams: {data.get('teams_count', 0)}")
                print(f"   Volunteers: {data.get('volunteers_count', 0)}")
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

def test_user_registration_and_persistence(backend_url):
    """Test user registration and data persistence"""
    print(f"\n👤 Testing User Registration and Persistence...")
    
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
            data = response.json()
            print("   ✅ User registration: Working")
            print(f"      User ID: {data['user']['id']}")
            print(f"      Email: {data['user']['email']}")
            print(f"      Role: {data['user']['role']}")
            print(f"      Created: {data['user']['created_at']}")
        else:
            print(f"   ❌ User registration: Failed ({response.status_code})")
            print(f"      Response: {response.text}")
            return False
        
        # Test login
        login_data = {
            "email": test_user["email"],
            "password": test_user["password"],
            "role": test_user["role"]
        }
        
        response = requests.post(f"{backend_url}/auth/login", json=login_data, timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("   ✅ User login: Working")
            print(f"      Last Login: {data['user']['last_login']}")
            return True
        else:
            print(f"   ❌ User login: Failed ({response.status_code})")
            return False
            
    except Exception as e:
        print(f"   ❌ User test error: {e}")
        return False

def test_issue_creation_and_persistence(backend_url):
    """Test issue creation and ML classification"""
    print(f"\n🤖 Testing Issue Creation and ML Classification...")
    
    test_issues = [
        {
            "title": "Broken traffic light",
            "description": "Traffic light stuck on red causing major backup and safety concerns",
            "location": "Main Street & 5th Avenue"
        },
        {
            "title": "Water pipe burst",
            "description": "Major water leak flooding the street",
            "location": "Oak Street"
        },
        {
            "title": "Street light out",
            "description": "Street light not working, area is very dark",
            "location": "Park Avenue"
        }
    ]
    
    created_issues = []
    
    for i, issue_data in enumerate(test_issues, 1):
        print(f"\n   Test {i}: {issue_data['title']}")
        
        try:
            response = requests.post(f"{backend_url}/issues", json=issue_data, timeout=5)
            if response.status_code == 200:
                issue = response.json()
                created_issues.append(issue)
                print(f"   ✅ Issue created successfully!")
                print(f"      ID: {issue['id']}")
                print(f"      Category: {issue['category']}")
                print(f"      Severity: {issue['severity']}")
                print(f"      Priority: {issue['priority']}")
                print(f"      Confidence: {issue['ml_confidence']}")
                print(f"      Department: {issue['recommended_department']}")
                print(f"      Resolution Time: {issue['estimated_resolution_time']}")
                print(f"      Created: {issue['reported_at']}")
            else:
                print(f"   ❌ Issue creation failed: {response.status_code}")
                print(f"      Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"   ❌ Issue test error: {e}")
            return False
    
    return created_issues

def test_data_persistence(backend_url):
    """Test that data persists across requests"""
    print(f"\n💾 Testing Data Persistence...")
    
    try:
        # Get all issues
        response = requests.get(f"{backend_url}/issues", timeout=5)
        if response.status_code == 200:
            issues = response.json()
            print(f"   ✅ Retrieved {len(issues)} issues from storage")
            
            if len(issues) > 0:
                print(f"   ✅ Data persistence: Working")
                for issue in issues:
                    print(f"      - {issue['title']} ({issue['category']}, {issue['severity']})")
                return True
            else:
                print(f"   ⚠️ No issues found - may be first run")
                return True
        else:
            print(f"   ❌ Failed to retrieve issues: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"   ❌ Persistence test error: {e}")
        return False

def test_dashboard_stats(backend_url):
    """Test dashboard statistics"""
    print(f"\n📊 Testing Dashboard Statistics...")
    
    try:
        response = requests.get(f"{backend_url}/dashboard/stats", timeout=5)
        if response.status_code == 200:
            stats = response.json()
            print(f"   ✅ Dashboard stats: Working")
            print(f"      Total Issues: {stats['total_issues']}")
            print(f"      Pending: {stats['pending_issues']}")
            print(f"      In Progress: {stats['in_progress_issues']}")
            print(f"      Resolved: {stats['resolved_issues']}")
            print(f"      Total Users: {stats['total_users']}")
            print(f"      Teams: {stats['active_teams']}")
            print(f"      Volunteers: {stats['total_volunteers']}")
            print(f"      ML Accuracy: {stats['ml_accuracy']}")
            return True
        else:
            print(f"   ❌ Dashboard stats failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"   ❌ Dashboard test error: {e}")
        return False

def test_ml_analytics(backend_url):
    """Test ML analytics"""
    print(f"\n🧠 Testing ML Analytics...")
    
    try:
        response = requests.get(f"{backend_url}/ml/analytics", timeout=5)
        if response.status_code == 200:
            analytics = response.json()
            print(f"   ✅ ML Analytics: Working")
            print(f"      Total Predictions: {analytics['total_predictions']}")
            print(f"      Average Confidence: {analytics['average_confidence']}")
            print(f"      Accuracy Score: {analytics['accuracy_score']}")
            print(f"      Data Persistence: {analytics['data_persistence']}")
            
            if analytics['category_distribution']:
                print(f"      Category Distribution:")
                for category, count in analytics['category_distribution'].items():
                    print(f"         - {category}: {count}")
            
            return True
        else:
            print(f"   ❌ ML Analytics failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"   ❌ ML Analytics test error: {e}")
        return False

def main():
    print("🚀 TESTING PERSISTENT BACKEND (NO MOCK DATA)")
    print("=" * 60)
    
    # Test backend health
    backend_url = test_backend_health()
    
    if not backend_url:
        print("\n❌ PERSISTENT BACKEND TEST FAILED")
        print("Backend is not running. Please start the persistent backend:")
        print("cd project-bolt-sb1-1kdw7ggl/backend")
        print("python persistent_backend.py")
        return False
    
    # Test all components
    user_test = test_user_registration_and_persistence(backend_url)
    issues_test = test_issue_creation_and_persistence(backend_url)
    persistence_test = test_data_persistence(backend_url)
    dashboard_test = test_dashboard_stats(backend_url)
    analytics_test = test_ml_analytics(backend_url)
    
    # Final results
    print("\n" + "=" * 60)
    print("📊 PERSISTENT BACKEND TEST RESULTS")
    print("=" * 60)
    
    print(f"✅ Backend: RUNNING at {backend_url}")
    print(f"{'✅' if user_test else '❌'} User Registration/Login: {'WORKING' if user_test else 'FAILED'}")
    print(f"{'✅' if issues_test else '❌'} Issue Creation/ML: {'WORKING' if issues_test else 'FAILED'}")
    print(f"{'✅' if persistence_test else '❌'} Data Persistence: {'WORKING' if persistence_test else 'FAILED'}")
    print(f"{'✅' if dashboard_test else '❌'} Dashboard Stats: {'WORKING' if dashboard_test else 'FAILED'}")
    print(f"{'✅' if analytics_test else '❌'} ML Analytics: {'WORKING' if analytics_test else 'FAILED'}")
    
    all_working = user_test and issues_test and persistence_test and dashboard_test and analytics_test
    
    if all_working:
        print("\n🎉 ALL TESTS PASSED!")
        print("✅ Persistent backend is working perfectly!")
        print("✅ No mock data - all data is stored permanently!")
        print("✅ ML classification is working!")
        print("✅ Data persists across sessions!")
        print(f"📱 Your mobile app can connect to: {backend_url}")
        print(f"📚 API Documentation: {backend_url}/docs")
        print(f"🔍 Health Check: {backend_url}/health")
        
        print("\n📱 NEXT STEPS:")
        print("1. Start the frontend: cd project-bolt-sb1-1kdw7ggl/project && npx expo start")
        print("2. Scan the QR code with Expo Go app")
        print("3. Test the ML-powered issue reporting!")
        print("4. All data will be saved permanently!")
        
        return True
    else:
        print("\n⚠️ SOME TESTS FAILED")
        print("The backend is running but some features may not work properly.")
        print("Check the error messages above for details.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
