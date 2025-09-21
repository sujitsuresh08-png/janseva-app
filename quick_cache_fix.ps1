Write-Host "Quick Metro Cache Fix..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Stop Metro processes..." -ForegroundColor Yellow
Get-Process -Name "node" -ErrorAction SilentlyContinue | Stop-Process -Force

Write-Host ""
Write-Host "Step 2: Navigate to project..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"

Write-Host ""
Write-Host "Step 3: Clear Metro cache only..." -ForegroundColor Yellow
if (Test-Path ".expo") {
    Write-Host "Clearing .expo cache..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force ".expo"
    Write-Host "✅ .expo cache cleared" -ForegroundColor Green
} else {
    Write-Host "ℹ️ .expo cache not found" -ForegroundColor Cyan
}
if (Test-Path ".metro") {
    Write-Host "Clearing .metro cache..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force ".metro"
    Write-Host "✅ .metro cache cleared" -ForegroundColor Green
} else {
    Write-Host "ℹ️ .metro cache not found" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Step 4: Start with clear cache..." -ForegroundColor Yellow
$env:EXPO_NO_TELEMETRY = "1"
npx expo start --clear --reset-cache

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
