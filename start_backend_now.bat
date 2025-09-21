@echo off
echo Starting MongoDB Atlas Backend NOW...
echo.

cd "project-bolt-sb1-1kdw7ggl\backend"

echo Installing dependencies...
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

echo.
echo Starting MongoDB Atlas Backend...
echo This will connect to your MongoDB Atlas database
echo.
python mongodb_atlas_backend.py

pause
