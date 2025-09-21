@echo off
echo Starting MongoDB Atlas Backend and Testing Connection...
echo.

echo Step 1: Installing dependencies...
cd "project-bolt-sb1-1kdw7ggl\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

echo.
echo Step 2: Starting MongoDB Atlas Backend...
echo This will connect to your MongoDB Atlas database
echo.
start "MongoDB Atlas Backend" cmd /k "python mongodb_atlas_backend.py"

echo Waiting for backend to start...
timeout /t 10 /nobreak > nul

echo.
echo Step 3: Testing backend connection...
cd ".."
python -c "import requests; print('Testing backend...'); response = requests.get('http://localhost:8000/health', timeout=5); print('✅ Backend is running:', response.json())" 2>nul || echo "❌ Backend not responding - check the backend terminal"

echo.
echo Step 4: Starting Mobile App...
cd "project-bolt-sb1-1kdw7ggl\project"
start "Mobile App" cmd /k "set EXPO_NO_TELEMETRY=1 && npm run dev"

echo.
echo ========================================
echo System Started!
echo ========================================
echo.
echo MongoDB Atlas Backend: Running
echo Mobile App: Starting
echo.
echo All user inputs will now be stored in MongoDB Atlas
echo Check the backend terminal for connection status
echo.
pause
