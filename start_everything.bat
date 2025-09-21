@echo off
echo 🚀 Starting Complete ML-Powered Mobile App...
echo.

echo Step 1: Starting Backend...
start "Backend Server" cmd /k "cd /d \"%~dp0project-bolt-sb1-1kdw7ggl\backend\" && python persistent_backend.py"

echo Waiting for backend to start...
timeout /t 5 /nobreak >nul

echo Step 2: Starting Frontend...
start "Mobile App" cmd /k "cd /d \"%~dp0project-bolt-sb1-1kdw7ggl\project\" && npx expo start"

echo.
echo ✅ Both backend and frontend are starting!
echo 📱 Look for the QR code in the Mobile App window
echo 🌐 Backend will be available at http://localhost:8000 (or similar port)
echo 📚 API Documentation: http://localhost:8000/docs
echo.
echo Press any key to exit this launcher...
pause >nul
