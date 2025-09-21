@echo off
echo Fixing Mobile App Loading Issue...
echo.

echo Step 1: Stop all Metro processes...
taskkill /f /im node.exe 2>nul
taskkill /f /im expo.exe 2>nul

echo.
echo Step 2: Clear all caches...
cd "project-bolt-sb1-1kdw7ggl\project"

echo Clearing node_modules...
if exist node_modules rmdir /s /q node_modules

echo Clearing package-lock.json...
if exist package-lock.json del package-lock.json

echo Clearing Expo cache...
if exist .expo rmdir /s /q .expo
if exist .metro rmdir /s /q .metro

echo.
echo Step 3: Install fresh dependencies...
npm install

echo.
echo Step 4: Install AsyncStorage...
npm install @react-native-async-storage/async-storage

echo.
echo Step 5: Start with tunnel mode (for better connectivity)...
set EXPO_NO_TELEMETRY=1
npx expo start --tunnel --clear

pause
