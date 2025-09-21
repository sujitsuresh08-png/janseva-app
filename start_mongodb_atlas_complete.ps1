Write-Host "Starting MongoDB Atlas Backend for Data Storage..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Installing MongoDB dependencies..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

Write-Host ""
Write-Host "Step 2: Starting MongoDB Atlas Backend..." -ForegroundColor Yellow
Write-Host "This will connect to your MongoDB Atlas database and store all user data" -ForegroundColor Cyan
Write-Host ""
python mongodb_atlas_backend.py

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
