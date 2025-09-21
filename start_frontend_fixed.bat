@echo off
echo Starting Mobile App Frontend...
echo.

cd "project-bolt-sb1-1kdw7ggl\project"

echo Setting environment variable...
set EXPO_NO_TELEMETRY=1

echo Starting Expo development server...
npm run dev

pause
