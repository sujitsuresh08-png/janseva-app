@echo off
echo Starting MongoDB Atlas Backend...
echo.

echo Installing dependencies...
cd "project-bolt-sb1-1kdw7ggl\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

echo.
echo Starting MongoDB Atlas Backend...
python mongodb_atlas_backend.py

pause
