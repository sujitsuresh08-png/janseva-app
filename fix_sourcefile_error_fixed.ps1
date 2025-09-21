Write-Host "Fixing Source File Error in Mobile App..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Cleaning project..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"

Write-Host "Clearing node_modules..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    Remove-Item -Recurse -Force "node_modules"
    Write-Host "✅ node_modules removed" -ForegroundColor Green
} else {
    Write-Host "ℹ️ node_modules not found" -ForegroundColor Cyan
}

Write-Host "Clearing package-lock.json..." -ForegroundColor Yellow
if (Test-Path "package-lock.json") {
    Remove-Item -Force "package-lock.json"
    Write-Host "✅ package-lock.json removed" -ForegroundColor Green
} else {
    Write-Host "ℹ️ package-lock.json not found" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Step 2: Installing fresh dependencies..." -ForegroundColor Yellow
npm install

Write-Host ""
Write-Host "Step 3: Clearing Expo cache..." -ForegroundColor Yellow
npx expo start --clear

Write-Host ""
Write-Host "Step 4: Starting mobile app with clean cache..." -ForegroundColor Yellow
$env:EXPO_NO_TELEMETRY = "1"
$env:EXPO_DEBUG = "1"
npm run dev

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
