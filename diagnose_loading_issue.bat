@echo off
echo Diagnosing Mobile App Loading Issue...
echo.

echo Checking network connectivity...
ping -n 1 expo.dev >nul 2>&1
if %errorlevel%==0 (
    echo ✅ Internet connection working
) else (
    echo ❌ Internet connection issues
)

echo.
echo Checking if backend is running...
python -c "import requests; print('Backend status:', requests.get('http://localhost:8000/health', timeout=3).json())" 2>nul || echo ❌ Backend not running

echo.
echo Checking Expo CLI version...
npx expo --version

echo.
echo Checking project dependencies...
cd "project-bolt-sb1-1kdw7ggl\project"
if exist node_modules (
    echo ✅ node_modules exists
) else (
    echo ❌ node_modules missing - run npm install
)

if exist package.json (
    echo ✅ package.json exists
) else (
    echo ❌ package.json missing
)

echo.
echo Checking AsyncStorage...
if exist "node_modules\@react-native-async-storage" (
    echo ✅ AsyncStorage installed
) else (
    echo ❌ AsyncStorage missing - run npm install @react-native-async-storage/async-storage
)

echo.
echo ========================================
echo DIAGNOSIS COMPLETE
echo ========================================
echo.
echo If you see any ❌ errors above, fix them first.
echo Then try running: fix_loading_issue.bat
echo.

pause
