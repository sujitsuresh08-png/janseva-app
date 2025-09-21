@echo off
echo Starting Mobile App...
echo.

echo Step 1: Installing AsyncStorage...
cd "project-bolt-sb1-1kdw7ggl\project"
npm install @react-native-async-storage/async-storage

echo.
echo Step 2: Starting Mobile App...
set EXPO_NO_TELEMETRY=1
npm run dev

pause
