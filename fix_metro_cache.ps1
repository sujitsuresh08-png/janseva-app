Write-Host "Fixing Metro Cache Issues..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Stop any running Metro processes..." -ForegroundColor Yellow
Get-Process -Name "node" -ErrorAction SilentlyContinue | Stop-Process -Force
Get-Process -Name "expo" -ErrorAction SilentlyContinue | Stop-Process -Force

Write-Host ""
Write-Host "Step 2: Navigate to project directory..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"

Write-Host ""
Write-Host "Step 3: Clear all caches..." -ForegroundColor Yellow
Write-Host "Clearing node_modules..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    Remove-Item -Recurse -Force "node_modules"
}

Write-Host "Clearing package-lock.json..." -ForegroundColor Yellow
if (Test-Path "package-lock.json") {
    Remove-Item -Force "package-lock.json"
}

Write-Host "Clearing Metro cache..." -ForegroundColor Yellow
if (Test-Path ".expo") {
    Remove-Item -Recurse -Force ".expo"
    Write-Host "✅ .expo cache cleared" -ForegroundColor Green
} else {
    Write-Host "ℹ️ .expo cache not found" -ForegroundColor Cyan
}
if (Test-Path ".metro") {
    Remove-Item -Recurse -Force ".metro"
    Write-Host "✅ .metro cache cleared" -ForegroundColor Green
} else {
    Write-Host "ℹ️ .metro cache not found" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Step 4: Install fresh dependencies..." -ForegroundColor Yellow
npm install

Write-Host ""
Write-Host "Step 5: Clear Expo cache and start..." -ForegroundColor Yellow
$env:EXPO_NO_TELEMETRY = "1"
npx expo start --clear --reset-cache

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
