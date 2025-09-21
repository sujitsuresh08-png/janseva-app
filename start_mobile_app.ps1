Write-Host "Starting Mobile App with Backend..." -ForegroundColor Green
Write-Host ""

Write-Host "Starting Backend Server..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\backend'; python persistent_backend.py"

Write-Host "Waiting for backend to start..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

Write-Host "Starting Mobile App..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\project'; `$env:EXPO_NO_TELEMETRY='1'; npm run dev"

Write-Host ""
Write-Host "Both backend and mobile app are starting..." -ForegroundColor Green
Write-Host ""
Write-Host "Backend will be available at: http://localhost:8001" -ForegroundColor Cyan
Write-Host "Mobile app will show QR code for scanning" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
