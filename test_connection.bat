@echo off
echo Testing MongoDB Atlas Connection...
echo.

echo Installing required packages...
pip install motor pymongo

echo.
echo Testing connection...
python -c "
import asyncio
import sys

async def test_connection():
    try:
        from motor.motor_asyncio import AsyncIOMotorClient
        print('Connecting to MongoDB Atlas...')
        client = AsyncIOMotorClient('mongodb+srv://sujitsuresh1209_db_user:PnJWEwW7oqNCVK0g@cluster0.mdbrkbk.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0')
        await client.admin.command('ping')
        print('✅ Connection successful!')
        client.close()
        return True
    except Exception as e:
        print(f'❌ Connection failed: {e}')
        return False

result = asyncio.run(test_connection())
if result:
    print('🎉 MongoDB Atlas is ready!')
else:
    print('❌ Please check Network Access settings in MongoDB Atlas')
"

pause
