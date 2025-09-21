#!/usr/bin/env python3
"""
Test MongoDB Atlas Connection
"""

import asyncio
import sys

async def test_mongodb_connection():
    """Test MongoDB Atlas connection"""
    print("🔍 Testing MongoDB Atlas connection...")
    
    try:
        # Import required modules
        from motor.motor_asyncio import AsyncIOMotorClient
        
        # Your MongoDB Atlas connection string
        MONGODB_ATLAS_URL = "mongodb+srv://sujitsuresh1209_db_user:PnJWEwW7oqNCVK0g@cluster0.mdbrkbk.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
        
        print("📡 Connecting to MongoDB Atlas...")
        client = AsyncIOMotorClient(MONGODB_ATLAS_URL)
        
        # Test connection with ping
        print("🏓 Pinging database...")
        await client.admin.command('ping')
        print("✅ Connection successful!")
        
        # Get database info
        db = client.civic_issues_db
        collections = await db.list_collection_names()
        
        print(f"📊 Database: civic_issues_db")
        print(f"📁 Collections: {collections}")
        print(f"🔗 Connection string: {MONGODB_ATLAS_URL}")
        
        # Close connection
        client.close()
        print("✅ Test completed successfully!")
        return True
        
    except ImportError as e:
        print(f"❌ Missing dependencies: {e}")
        print("💡 Install dependencies with: pip install motor pymongo")
        return False
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Check if your IP is added to Network Access")
        print("2. Wait 1-2 minutes for changes to take effect")
        print("3. Verify your username/password in the connection string")
        print("4. Check if your MongoDB Atlas cluster is running")
        return False

def main():
    print("🌐 MongoDB Atlas Connection Test")
    print("=" * 50)
    
    # Run the async test
    success = asyncio.run(test_mongodb_connection())
    
    if success:
        print("\n🎉 MongoDB Atlas is ready!")
        print("🚀 You can now start the backend with:")
        print("   python start_mongodb_atlas_backend.py")
    else:
        print("\n❌ MongoDB Atlas connection failed")
        print("📋 Please check the Network Access settings in MongoDB Atlas")

if __name__ == "__main__":
    main()
