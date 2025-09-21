Write-Host "Starting MongoDB Atlas Backend NOW..." -ForegroundColor Green
Write-Host ""

Set-Location "project-bolt-sb1-1kdw7ggl\backend"

Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

Write-Host ""
Write-Host "Starting MongoDB Atlas Backend..." -ForegroundColor Yellow
Write-Host "This will connect to your MongoDB Atlas database" -ForegroundColor Cyan
Write-Host ""
python mongodb_atlas_backend.py

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
