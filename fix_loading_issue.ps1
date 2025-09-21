Write-Host "Fixing Mobile App Loading Issue..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Stop all Metro processes..." -ForegroundColor Yellow
Get-Process -Name "node" -ErrorAction SilentlyContinue | Stop-Process -Force
Get-Process -Name "expo" -ErrorAction SilentlyContinue | Stop-Process -Force

Write-Host ""
Write-Host "Step 2: Clear all caches..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"

Write-Host "Clearing node_modules..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    Remove-Item -Recurse -Force "node_modules"
}

Write-Host "Clearing package-lock.json..." -ForegroundColor Yellow
if (Test-Path "package-lock.json") {
    Remove-Item -Force "package-lock.json"
}

Write-Host "Clearing Expo cache..." -ForegroundColor Yellow
if (Test-Path ".expo") {
    Remove-Item -Recurse -Force ".expo"
}
if (Test-Path ".metro") {
    Remove-Item -Recurse -Force ".metro"
}

Write-Host ""
Write-Host "Step 3: Install fresh dependencies..." -ForegroundColor Yellow
npm install

Write-Host ""
Write-Host "Step 4: Install AsyncStorage..." -ForegroundColor Yellow
npm install @react-native-async-storage/async-storage

Write-Host ""
Write-Host "Step 5: Start with tunnel mode (for better connectivity)..." -ForegroundColor Yellow
$env:EXPO_NO_TELEMETRY = "1"
npx expo start --tunnel --clear

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
