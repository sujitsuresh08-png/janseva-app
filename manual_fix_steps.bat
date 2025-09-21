@echo off
echo Manual Fix Steps for Source File Error
echo =====================================
echo.

echo Step 1: Navigate to project directory
cd "project-bolt-sb1-1kdw7ggl\project"
echo Current directory: %CD%
echo.

echo Step 2: Remove node_modules (if exists)
if exist node_modules (
    echo Removing node_modules...
    rmdir /s /q node_modules
    echo ✅ node_modules removed
) else (
    echo ℹ️ node_modules not found
)
echo.

echo Step 3: Remove package-lock.json (if exists)
if exist package-lock.json (
    echo Removing package-lock.json...
    del package-lock.json
    echo ✅ package-lock.json removed
) else (
    echo ℹ️ package-lock.json not found
)
echo.

echo Step 4: Install dependencies
echo Installing npm packages...
npm install
echo.

echo Step 5: Clear Expo cache and start
echo Starting Expo with clear cache...
set EXPO_NO_TELEMETRY=1
npx expo start --clear

pause
