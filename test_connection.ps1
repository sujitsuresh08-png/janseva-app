Write-Host "Testing MongoDB Atlas Connection..." -ForegroundColor Green
Write-Host ""

Write-Host "Installing required packages..." -ForegroundColor Yellow
pip install motor pymongo

Write-Host ""
Write-Host "Testing connection..." -ForegroundColor Yellow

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

Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
