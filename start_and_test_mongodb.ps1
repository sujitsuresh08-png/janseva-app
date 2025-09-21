Write-Host "Starting MongoDB Atlas Backend and Testing Connection..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Installing dependencies..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

Write-Host ""
Write-Host "Step 2: Starting MongoDB Atlas Backend..." -ForegroundColor Yellow
Write-Host "This will connect to your MongoDB Atlas database" -ForegroundColor Cyan
Write-Host ""
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\backend'; python mongodb_atlas_backend.py"

Write-Host "Waiting for backend to start..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

Write-Host ""
Write-Host "Step 3: Testing backend connection..." -ForegroundColor Yellow
Set-Location ".."
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/health" -TimeoutSec 5
    Write-Host "✅ Backend is running:" -ForegroundColor Green
    Write-Host "   Database: $($response.database)" -ForegroundColor Cyan
    Write-Host "   Connection: $($response.connection)" -ForegroundColor Cyan
} catch {
    Write-Host "❌ Backend not responding - check the backend terminal" -ForegroundColor Red
}

Write-Host ""
Write-Host "Step 4: Starting Mobile App..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\project'; `$env:EXPO_NO_TELEMETRY='1'; npm run dev"

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "System Started!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "MongoDB Atlas Backend: Running" -ForegroundColor Cyan
Write-Host "Mobile App: Starting" -ForegroundColor Cyan
Write-Host ""
Write-Host "All user inputs will now be stored in MongoDB Atlas" -ForegroundColor Yellow
Write-Host "Check the backend terminal for connection status" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
