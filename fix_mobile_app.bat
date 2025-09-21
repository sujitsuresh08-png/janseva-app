@echo off
echo Fixing Mobile App Issues...
echo.

echo Step 1: Installing frontend dependencies...
cd "project-bolt-sb1-1kdw7ggl\project"
npm install

echo.
echo Step 2: Clearing Expo cache...
npx expo start --clear

echo.
echo Step 3: Starting mobile app...
set EXPO_NO_TELEMETRY=1
npm run dev

pause
