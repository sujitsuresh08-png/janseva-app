#!/usr/bin/env python3
"""
Mobile App Troubleshooting Script
"""

import subprocess
import sys
import os
import requests
import json

def check_backend_status():
    """Check if backend is running"""
    print("🔍 Checking backend status...")
    
    # Try different ports
    ports = [8000, 8001, 8002, 8003, 8004, 8005]
    
    for port in ports:
        try:
            response = requests.get(f"http://localhost:{port}/health", timeout=2)
            if response.status_code == 200:
                print(f"✅ Backend found at port {port}")
                return port
        except:
            continue
    
    print("❌ Backend not found on any port")
    return None

def check_frontend_dependencies():
    """Check if frontend dependencies are installed"""
    print("🔍 Checking frontend dependencies...")
    
    try:
        # Change to project directory
        project_dir = os.path.join(os.path.dirname(__file__), "project-bolt-sb1-1kdw7ggl", "project")
        
        # Check if node_modules exists
        node_modules_path = os.path.join(project_dir, "node_modules")
        if os.path.exists(node_modules_path):
            print("✅ node_modules directory exists")
        else:
            print("❌ node_modules directory not found")
            return False
        
        # Check package.json
        package_json_path = os.path.join(project_dir, "package.json")
        if os.path.exists(package_json_path):
            print("✅ package.json exists")
        else:
            print("❌ package.json not found")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error checking dependencies: {e}")
        return False

def install_frontend_dependencies():
    """Install frontend dependencies"""
    print("📦 Installing frontend dependencies...")
    
    try:
        project_dir = os.path.join(os.path.dirname(__file__), "project-bolt-sb1-1kdw7ggl", "project")
        
        # Change to project directory
        os.chdir(project_dir)
        
        # Install dependencies
        result = subprocess.run([sys.executable, "-m", "npm", "install"], 
                              capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully")
            return True
        else:
            print(f"❌ Failed to install dependencies: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def check_expo_cli():
    """Check if Expo CLI is installed"""
    print("🔍 Checking Expo CLI...")
    
    try:
        result = subprocess.run(["npx", "expo", "--version"], 
                              capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print(f"✅ Expo CLI version: {result.stdout.strip()}")
            return True
        else:
            print("❌ Expo CLI not found")
            return False
            
    except Exception as e:
        print(f"❌ Error checking Expo CLI: {e}")
        return False

def check_network_connectivity():
    """Check network connectivity"""
    print("🔍 Checking network connectivity...")
    
    try:
        # Test internet connection
        response = requests.get("https://www.google.com", timeout=5)
        if response.status_code == 200:
            print("✅ Internet connection working")
        else:
            print("❌ Internet connection issues")
            return False
        
        # Test Expo servers
        response = requests.get("https://expo.dev", timeout=5)
        if response.status_code == 200:
            print("✅ Expo servers accessible")
        else:
            print("❌ Expo servers not accessible")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Network connectivity issues: {e}")
        return False

def clear_expo_cache():
    """Clear Expo cache"""
    print("🧹 Clearing Expo cache...")
    
    try:
        project_dir = os.path.join(os.path.dirname(__file__), "project-bolt-sb1-1kdw7ggl", "project")
        os.chdir(project_dir)
        
        # Clear Expo cache
        result = subprocess.run(["npx", "expo", "start", "--clear"], 
                              capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✅ Expo cache cleared")
            return True
        else:
            print(f"❌ Failed to clear cache: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error clearing cache: {e}")
        return False

def main():
    print("🔧 Mobile App Troubleshooting")
    print("=" * 50)
    
    # Check backend
    backend_port = check_backend_status()
    
    # Check frontend dependencies
    deps_ok = check_frontend_dependencies()
    
    # Check Expo CLI
    expo_ok = check_expo_cli()
    
    # Check network
    network_ok = check_network_connectivity()
    
    print("\n" + "=" * 50)
    print("📋 Troubleshooting Results:")
    print(f"Backend: {'✅ Running' if backend_port else '❌ Not running'}")
    print(f"Dependencies: {'✅ OK' if deps_ok else '❌ Missing'}")
    print(f"Expo CLI: {'✅ OK' if expo_ok else '❌ Missing'}")
    print(f"Network: {'✅ OK' if network_ok else '❌ Issues'}")
    
    print("\n" + "=" * 50)
    print("🔧 Recommended Actions:")
    
    if not backend_port:
        print("1. Start the backend: python start_mongodb_atlas_backend.py")
    
    if not deps_ok:
        print("2. Install dependencies: npm install")
    
    if not expo_ok:
        print("3. Install Expo CLI: npm install -g @expo/cli")
    
    if not network_ok:
        print("4. Check internet connection")
    
    print("5. Clear Expo cache: npx expo start --clear")
    print("6. Restart the mobile app")
    
    print("\n" + "=" * 50)
    print("🚀 Quick Fix Commands:")
    print("cd project-bolt-sb1-1kdw7ggl/project")
    print("npm install")
    print("npx expo start --clear")

if __name__ == "__main__":
    main()
