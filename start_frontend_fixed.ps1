Write-Host "Starting Mobile App Frontend..." -ForegroundColor Green
Write-Host ""

Set-Location "project-bolt-sb1-1kdw7ggl\project"

Write-Host "Setting environment variable..." -ForegroundColor Yellow
$env:EXPO_NO_TELEMETRY = "1"

Write-Host "Starting Expo development server..." -ForegroundColor Yellow
npm run dev

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
