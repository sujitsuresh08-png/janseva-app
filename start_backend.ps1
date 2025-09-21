# PowerShell script to start the backend
Write-Host "🚀 Starting Persistent ML Backend (No Mock Data)..." -ForegroundColor Green
Set-Location "project-bolt-sb1-1kdw7ggl\backend"
python persistent_backend.py
