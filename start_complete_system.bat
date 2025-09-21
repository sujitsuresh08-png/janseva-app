@echo off
echo Starting Complete System with MongoDB Atlas...
echo.

echo Step 1: Starting MongoDB Atlas Backend...
start "MongoDB Atlas Backend" cmd /k "cd /d \"%~dp0project-bolt-sb1-1kdw7ggl\backend\" && python mongodb_atlas_backend.py"

echo Waiting for backend to start...
timeout /t 5 /nobreak > nul

echo.
echo Step 2: Starting Mobile App Frontend...
start "Mobile App" cmd /k "cd /d \"%~dp0project-bolt-sb1-1kdw7ggl\project\" && set EXPO_NO_TELEMETRY=1 && npm run dev"

echo.
echo ========================================
echo System Started Successfully!
echo ========================================
echo.
echo Backend: MongoDB Atlas (Cloud Database)
echo Frontend: Mobile App with QR Code
echo.
echo All user inputs will be stored in MongoDB Atlas
echo Check the backend terminal for connection status
echo.
echo Press any key to exit...
pause > nul
