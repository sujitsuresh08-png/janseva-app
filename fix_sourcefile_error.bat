@echo off
echo Fixing Source File Error in Mobile App...
echo.

echo Step 1: Cleaning project...
cd "project-bolt-sb1-1kdw7ggl\project"

echo Clearing node_modules...
if exist node_modules rmdir /s /q node_modules

echo Clearing package-lock.json...
if exist package-lock.json del package-lock.json

echo.
echo Step 2: Installing fresh dependencies...
npm install

echo.
echo Step 3: Clearing Expo cache...
npx expo start --clear

echo.
echo Step 4: Starting mobile app with clean cache...
set EXPO_NO_TELEMETRY=1
set EXPO_DEBUG=1
npm run dev

pause
