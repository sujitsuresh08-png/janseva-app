@echo off
echo Testing MongoDB Atlas Backend Connection...
echo.

python -c "import requests; print('Testing backend...'); response = requests.get('http://localhost:8000/health', timeout=5); print('Backend response:', response.json())" 2>nul || echo Backend not running - start it first

echo.
echo If backend is not running, start it with:
echo cd project-bolt-sb1-1kdw7ggl\backend
echo python mongodb_atlas_backend.py

pause
