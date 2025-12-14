@echo off
echo ========================================
echo  IntelliFresh Backend Startup Script
echo ========================================
echo.

cd backend

echo Checking if virtual environment exists...
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
    echo.
)

echo Activating virtual environment...
call venv\Scripts\activate

echo.
python check_dependencies.py
if %errorlevel% neq 0 (
    pip install -r requirements.txt
    echo.
)

echo.
echo ========================================
echo  Starting FastAPI Server...
echo ========================================
echo  Server URL: http://localhost:8000
echo  API Docs: http://localhost:8000/docs
echo ========================================
echo.

python main.py

pause
