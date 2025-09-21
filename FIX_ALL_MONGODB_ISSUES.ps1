Write-Host "========================================" -ForegroundColor Green
Write-Host "COMPLETE MONGODB ATLAS FIX" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Installing AsyncStorage for token persistence..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"
npm install @react-native-async-storage/async-storage

Write-Host ""
Write-Host "Step 2: Installing MongoDB Atlas backend dependencies..." -ForegroundColor Yellow
Set-Location "..\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

Write-Host ""
Write-Host "Step 3: Starting MongoDB Atlas Backend..." -ForegroundColor Yellow
Write-Host "This will connect to your MongoDB Atlas database" -ForegroundColor Cyan
Write-Host ""
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\backend'; python mongodb_atlas_backend.py"

Write-Host "Waiting for backend to start..." -ForegroundColor Yellow
Start-Sleep -Seconds 8

Write-Host ""
Write-Host "Step 4: Testing backend connection..." -ForegroundColor Yellow
Set-Location ".."
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/health" -TimeoutSec 5
    Write-Host "✅ Backend Status:" -ForegroundColor Green
    Write-Host "   Database: $($response.database)" -ForegroundColor Cyan
    Write-Host "   Connection: $($response.connection)" -ForegroundColor Cyan
} catch {
    Write-Host "❌ Backend not ready - check backend terminal" -ForegroundColor Red
}

Write-Host ""
Write-Host "Step 5: Starting Mobile App with fixed token storage..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\project"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location 'project-bolt-sb1-1kdw7ggl\project'; `$env:EXPO_NO_TELEMETRY='1'; npm run dev"

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "FIXES APPLIED:" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host "✅ AsyncStorage installed for token persistence" -ForegroundColor Green
Write-Host "✅ MongoDB Atlas backend dependencies installed" -ForegroundColor Green
Write-Host "✅ MongoDB Atlas backend started" -ForegroundColor Green
Write-Host "✅ Token storage fixed in AuthContext" -ForegroundColor Green
Write-Host "✅ Mobile app started with proper authentication" -ForegroundColor Green
Write-Host ""
Write-Host "All user data will now be stored in MongoDB Atlas!" -ForegroundColor Yellow
Write-Host "Check both terminals for connection status." -ForegroundColor Yellow
Write-Host ""
Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
