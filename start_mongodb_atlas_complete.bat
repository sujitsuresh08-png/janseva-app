@echo off
echo Starting MongoDB Atlas Backend for Data Storage...
echo.

echo Step 1: Installing MongoDB dependencies...
cd "project-bolt-sb1-1kdw7ggl\backend"
pip install fastapi uvicorn pydantic[email] python-multipart email-validator PyJWT passlib[bcrypt] motor pymongo beanie

echo.
echo Step 2: Starting MongoDB Atlas Backend...
echo This will connect to your MongoDB Atlas database and store all user data
echo.
python mongodb_atlas_backend.py

pause
