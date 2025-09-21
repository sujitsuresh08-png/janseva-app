@echo off
echo Starting Mobile App with Backend...
echo.

echo Starting Backend Server...
start "Backend Server" cmd /k "cd /d \"%~dp0project-bolt-sb1-1kdw7ggl\backend\" && python persistent_backend.py"

echo Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo Starting Mobile App...
start "Mobile App" cmd /k "cd /d \"%~dp0project-bolt-sb1-1kdw7ggl\project\" && set EXPO_NO_TELEMETRY=1 && npm run dev"

echo.
echo Both backend and mobile app are starting...
echo.
echo Backend will be available at: http://localhost:8001
echo Mobile app will show QR code for scanning
echo.
echo Press any key to exit...
pause > nul
