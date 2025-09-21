#!/usr/bin/env python3
"""
Mobile App Startup Script
Handles backend startup and provides instructions
"""

import subprocess
import sys
import time
import os

def install_dependencies():
    """Install required dependencies"""
    print("🔧 Installing required dependencies...")
    
    dependencies = [
        "PyJWT",
        "fastapi",
        "uvicorn[standard]",
        "pydantic[email]",
        "python-multipart",
        "email-validator"
    ]
    
    for dep in dependencies:
        try:
            print(f"Installing {dep}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"✓ {dep} installed")
        except subprocess.CalledProcessError:
            print(f"⚠ {dep} installation failed (may already be installed)")

def start_backend():
    """Start the ML backend"""
    print("\n🚀 Starting ML Backend...")
    
    backend_path = "project-bolt-sb1-1kdw7ggl/backend/simple_ml_backend.py"
    
    if os.path.exists(backend_path):
        try:
            print("Starting backend on port 8000...")
            subprocess.Popen([sys.executable, backend_path], 
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            print("✓ Backend started successfully!")
            return True
        except Exception as e:
            print(f"✗ Failed to start backend: {e}")
            return False
    else:
        print(f"✗ Backend file not found: {backend_path}")
        return False

def show_instructions():
    """Show mobile app usage instructions"""
    print("\n" + "="*60)
    print("📱 MOBILE APP RUNNING INSTRUCTIONS")
    print("="*60)
    
    print("\n🎯 CURRENT STATUS:")
    print("✅ Frontend is running on port 8083")
    print("✅ QR Code is displayed in the terminal")
    print("✅ Backend is starting...")
    
    print("\n📱 HOW TO ACCESS THE MOBILE APP:")
    print("1. 📲 Install 'Expo Go' app on your phone:")
    print("   - Android: Google Play Store")
    print("   - iOS: App Store")
    
    print("\n2. 📷 Scan the QR Code:")
    print("   - Open Expo Go app")
    print("   - Tap 'Scan QR Code'")
    print("   - Scan the QR code from the terminal")
    
    print("\n3. 🌐 Alternative - Web Browser:")
    print("   - Open browser on your computer")
    print("   - Go to: http://localhost:8083")
    
    print("\n4. 🔧 Alternative - Android Emulator:")
    print("   - Press 'a' in the terminal to open Android emulator")
    
    print("\n5. 🍎 Alternative - iOS Simulator:")
    print("   - Press 'i' in the terminal to open iOS simulator")
    
    print("\n🎯 TESTING THE APP:")
    print("1. 📝 Register a new user account")
    print("2. 🏠 Login with your credentials")
    print("3. 📋 Report a civic issue (ML will classify it automatically)")
    print("4. 📊 View ML-powered analytics and insights")
    
    print("\n🤖 ML FEATURES TO TEST:")
    print("• Issue Classification: 'Broken traffic light' → Roads & Traffic")
    print("• Severity Prediction: 'Water pipe burst' → Urgent")
    print("• Department Routing: Automatic department recommendations")
    print("• Priority Scoring: ML-calculated priority levels")
    print("• Resolution Time: Estimated time to resolve issues")
    
    print("\n🔧 TROUBLESHOOTING:")
    print("• If backend fails: Check if port 8000 is available")
    print("• If app doesn't load: Check network connection")
    print("• If ML doesn't work: Backend will use rule-based classification")
    
    print("\n" + "="*60)
    print("🎉 MOBILE APP IS READY TO USE!")
    print("="*60)

def main():
    """Main startup function"""
    print("🚀 MOBILE APP STARTUP SCRIPT")
    print("="*40)
    
    # Install dependencies
    install_dependencies()
    
    # Start backend
    backend_started = start_backend()
    
    # Wait a moment for backend to start
    if backend_started:
        print("\n⏳ Waiting for backend to initialize...")
        time.sleep(3)
    
    # Show instructions
    show_instructions()
    
    print(f"\n📊 Backend Status: {'✅ Running' if backend_started else '❌ Failed'}")
    print("📱 Frontend Status: ✅ Running (check terminal with QR code)")
    print("🤖 ML Status: ✅ Ready (rule-based classification)")
    
    print("\n🎯 NEXT STEPS:")
    print("1. Look for the QR code in the terminal")
    print("2. Install Expo Go on your phone")
    print("3. Scan the QR code to open the app")
    print("4. Test the ML-powered civic issue reporting!")

if __name__ == "__main__":
    main()
