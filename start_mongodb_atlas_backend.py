#!/usr/bin/env python3
"""
Start MongoDB Atlas Backend
"""

import subprocess
import sys
import os

def main():
    print("🚀 Starting MongoDB Atlas Backend...")
    print("=" * 50)
    
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), "backend")
    os.chdir(backend_dir)
    
    try:
        # Install dependencies first
        print("📦 Installing dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed")
        
        # Start the MongoDB Atlas backend
        print("🚀 Starting MongoDB Atlas backend...")
        subprocess.run([sys.executable, "mongodb_atlas_backend.py"])
        
    except KeyboardInterrupt:
        print("\n👋 Backend stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
