@echo off
echo Fixing Metro Cache Issues...
echo.

echo Step 1: Stop any running Metro processes...
taskkill /f /im node.exe 2>nul
taskkill /f /im expo.exe 2>nul

echo.
echo Step 2: Navigate to project directory...
cd "project-bolt-sb1-1kdw7ggl\project"

echo.
echo Step 3: Clear all caches...
echo Clearing node_modules...
if exist node_modules rmdir /s /q node_modules

echo Clearing package-lock.json...
if exist package-lock.json del package-lock.json

echo Clearing Metro cache...
if exist .expo rmdir /s /q .expo
if exist .metro rmdir /s /q .metro

echo.
echo Step 4: Install fresh dependencies...
npm install

echo.
echo Step 5: Clear Expo cache and start...
set EXPO_NO_TELEMETRY=1
npx expo start --clear --reset-cache

pause
