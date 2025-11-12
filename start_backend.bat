@echo off
echo ====================================
echo Starting Dodo Upholstery Backend
echo ====================================
echo.

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)
echo.

echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install packages
    pause
    exit /b 1
)
echo.

echo ====================================
echo Backend server starting...
echo ====================================
echo The server will run at: http://localhost:5000
echo.
echo IMPORTANT: Before emails work, you need to:
echo 1. Open send_email.py
echo 2. Update SENDER_EMAIL with your Gmail address
echo 3. Update SENDER_PASSWORD with your Gmail App Password
echo    (Get it from: https://myaccount.google.com/apppasswords)
echo 4. Update RECIPIENT_EMAIL if needed
echo.
echo Press Ctrl+C to stop the server
echo ====================================
echo.

python send_email.py
