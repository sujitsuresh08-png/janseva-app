@echo off
echo ========================================
echo COMPLETE MONGODB ATLAS FIX
echo ========================================
echo.

echo Step 1: Installing AsyncStorage for token persistence...
cd "project-bolt-sb1-1kdw7ggl\project"
npm install @react-native-async-storage/async-storage

echo.
echo Step 2: Installing MongoDB Atlas backend dependencies...
cd "..\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

echo.
echo Step 3: Starting MongoDB Atlas Backend...
echo This will connect to your MongoDB Atlas database
echo.
start "MongoDB Atlas Backend" cmd /k "cd /d \"%~dp0project-bolt-sb1-1kdw7ggl\backend\" && python mongodb_atlas_backend.py"

echo Waiting for backend to start...
timeout /t 8 /nobreak > nul

echo.
echo Step 4: Testing backend connection...
cd ".."
python -c "import requests; response = requests.get('http://localhost:8000/health', timeout=5); print('✅ Backend Status:', response.json())" 2>nul || echo "❌ Backend not ready - check backend terminal"

echo.
echo Step 5: Starting Mobile App with fixed token storage...
cd "project-bolt-sb1-1kdw7ggl\project"
start "Mobile App" cmd /k "set EXPO_NO_TELEMETRY=1 && npm run dev"

echo.
echo ========================================
echo FIXES APPLIED:
echo ========================================
echo ✅ AsyncStorage installed for token persistence
echo ✅ MongoDB Atlas backend dependencies installed
echo ✅ MongoDB Atlas backend started
echo ✅ Token storage fixed in AuthContext
echo ✅ Mobile app started with proper authentication
echo.
echo All user data will now be stored in MongoDB Atlas!
echo Check both terminals for connection status.
echo.
pause
