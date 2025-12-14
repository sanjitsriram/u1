@echo off
echo ╔══════════════════════════════════════════════════════════════╗
echo ║            IntelliFresh - One Command Startup                ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo Starting both Backend and Frontend...
echo.

REM Start Backend in a new window
echo [1/2] Starting Backend Server...
start "IntelliFresh Backend" cmd /k "cd /d %~dp0backend && (if not exist venv (echo Creating virtual environment... && python -m venv venv)) && call venv\Scripts\activate && python check_dependencies.py && if errorlevel 1 (pip install -q -r requirements.txt) && echo. && echo ╔══════════════════════════════════════════════════════════════╗ && echo ║  Backend Server Running on http://localhost:8000             ║ && echo ║  API Docs: http://localhost:8000/docs                        ║ && echo ║  Keep this window open!                                      ║ && echo ╚══════════════════════════════════════════════════════════════╝ && echo. && python main.py"

REM Wait a bit for backend to start
echo Waiting for backend to initialize...
timeout /t 5 /nobreak >nul

REM Start Frontend in a new window
echo [2/2] Starting Frontend Server...
start "IntelliFresh Frontend" cmd /k "cd /d %~dp0u1 && (if not exist node_modules (echo Installing dependencies... && call npm install)) && echo. && echo ╔══════════════════════════════════════════════════════════════╗ && echo ║  Frontend App Running on http://localhost:3000               ║ && echo ║  Browser will open automatically                             ║ && echo ║  Keep this window open!                                      ║ && echo ╚══════════════════════════════════════════════════════════════╝ && echo. && call npm start"

echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║                    Both Servers Starting!                    ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo Backend Window: Backend is starting...
echo Frontend Window: Frontend is starting...
echo.
echo Browser will open automatically at http://localhost:3000
echo.
echo To stop the servers:
echo   - Close both terminal windows
echo   - Or press Ctrl+C in each window
echo.
pause
