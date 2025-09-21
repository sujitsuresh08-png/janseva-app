Write-Host "Starting MongoDB Atlas Backend..." -ForegroundColor Green
Write-Host ""

Write-Host "Installing dependencies..." -ForegroundColor Yellow
Set-Location "project-bolt-sb1-1kdw7ggl\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

Write-Host ""
Write-Host "Starting MongoDB Atlas Backend..." -ForegroundColor Yellow
python mongodb_atlas_backend.py

Write-Host "Press any key to exit..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
