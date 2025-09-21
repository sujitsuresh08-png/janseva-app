# PowerShell script to start everything
Write-Host "🚀 Starting Complete ML-Powered Mobile App..." -ForegroundColor Yellow
Write-Host ""

Write-Host "Step 1: Starting Backend..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\backend'; python persistent_backend.py"

Write-Host "Waiting for backend to start..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

Write-Host "Step 2: Starting Frontend..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\project'; npx expo start"

Write-Host ""
Write-Host "✅ Both backend and frontend are starting!" -ForegroundColor Green
Write-Host "📱 Look for the QR code in the Mobile App window" -ForegroundColor Cyan
Write-Host "🌐 Backend will be available at http://localhost:8000 (or similar port)" -ForegroundColor Blue
Write-Host "📚 API Documentation: http://localhost:8000/docs" -ForegroundColor Blue
Write-Host ""
Write-Host "Press any key to exit this launcher..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
