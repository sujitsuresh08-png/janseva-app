@echo off
echo Quick Metro Cache Fix...
echo.

echo Step 1: Stop Metro processes...
taskkill /f /im node.exe 2>nul

echo.
echo Step 2: Navigate to project...
cd "project-bolt-sb1-1kdw7ggl\project"

echo.
echo Step 3: Clear Metro cache only...
if exist .expo (
    echo Clearing .expo cache...
    rmdir /s /q .expo
    echo ✅ .expo cache cleared
) else (
    echo ℹ️ .expo cache not found
)
if exist .metro (
    echo Clearing .metro cache...
    rmdir /s /q .metro
    echo ✅ .metro cache cleared
) else (
    echo ℹ️ .metro cache not found
)

echo.
echo Step 4: Start with clear cache...
set EXPO_NO_TELEMETRY=1
npx expo start --clear --reset-cache

pause
