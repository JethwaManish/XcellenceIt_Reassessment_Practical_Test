@echo off
echo ============================================================
echo   Event Registration API - Starting Server
echo ============================================================
echo.

cd /d "%~dp0"

echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Starting Flask server...
echo.
python app.py

pause
