#!/usr/bin/env python3
"""
Check IP Address and Test MongoDB Atlas Connection
"""

import requests
import subprocess
import sys
import os

def get_public_ip():
    """Get the public IP address"""
    try:
        # Try multiple services to get IP
        services = [
            "https://ipinfo.io/ip",
            "https://ifconfig.me/ip",
            "https://api.ipify.org"
        ]
        
        for service in services:
            try:
                response = requests.get(service, timeout=5)
                if response.status_code == 200:
                    ip = response.text.strip()
                    print(f"✅ Your public IP address: {ip}")
                    return ip
            except:
                continue
        
        print("❌ Could not determine public IP address")
        return None
        
    except Exception as e:
        print(f"❌ Error getting IP: {e}")
        return None

def test_mongodb_connection():
    """Test MongoDB Atlas connection"""
    print("\n🔍 Testing MongoDB Atlas connection...")
    
    try:
        # Try to import required modules
        from motor.motor_asyncio import AsyncIOMotorClient
        import asyncio
        
        async def test_connection():
            try:
                # Your MongoDB Atlas connection string
                MONGODB_ATLAS_URL = "mongodb+srv://sujitsuresh1209_db_user:PnJWEwW7oqNCVK0g@cluster0.mdbrkbk.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
                
                client = AsyncIOMotorClient(MONGODB_ATLAS_URL)
                
                # Test connection
                await client.admin.command('ping')
                print("✅ MongoDB Atlas connection successful!")
                
                # Get database info
                db = client.civic_issues_db
                collections = await db.list_collection_names()
                print(f"📊 Database: civic_issues_db")
                print(f"📁 Collections: {collections}")
                
                client.close()
                return True
                
            except Exception as e:
                print(f"❌ MongoDB Atlas connection failed: {e}")
                return False
        
        # Run the async test
        return asyncio.run(test_connection())
        
    except ImportError as e:
        print(f"❌ Missing dependencies: {e}")
        print("💡 Install dependencies with: pip install motor pymongo")
        return False
    except Exception as e:
        print(f"❌ Error testing connection: {e}")
        return False

def main():
    print("🌐 MongoDB Atlas Network Access Helper")
    print("=" * 50)
    
    # Get public IP
    ip = get_public_ip()
    
    if ip:
        print(f"\n📋 Add this IP to MongoDB Atlas Network Access:")
        print(f"   IP Address: {ip}")
        print(f"   Comment: Development Machine")
        print(f"\n🔗 MongoDB Atlas Dashboard: https://cloud.mongodb.com/")
        print(f"   Go to: Network Access → Add IP Address")
    
    # Test connection
    print("\n" + "=" * 50)
    test_mongodb_connection()
    
    print("\n" + "=" * 50)
    print("📝 Next Steps:")
    print("1. Add your IP to MongoDB Atlas Network Access")
    print("2. Wait 1-2 minutes for changes to take effect")
    print("3. Run the backend: python start_mongodb_atlas_backend.py")
    print("4. Test the connection again")

if __name__ == "__main__":
    main()
