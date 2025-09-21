import requests
import json

print("Testing MongoDB Atlas Backend...")

try:
    # Test backend health
    response = requests.get("http://localhost:8000/health", timeout=5)
    if response.status_code == 200:
        print("✅ Backend is running")
        data = response.json()
        print(f"Database: {data.get('database', 'Unknown')}")
    else:
        print("❌ Backend not responding")
        
    # Test root endpoint
    response = requests.get("http://localhost:8000/", timeout=5)
    if response.status_code == 200:
        print("✅ Backend root endpoint working")
        data = response.json()
        print(f"Message: {data.get('message', 'No message')}")
    else:
        print("❌ Backend root endpoint failed")
        
except Exception as e:
    print(f"❌ Error: {e}")
    print("Backend is not running. Start it with:")
    print("cd project-bolt-sb1-1kdw7ggl/backend")
    print("python mongodb_atlas_backend.py")
