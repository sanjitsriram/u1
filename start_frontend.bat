@echo off
echo ========================================
echo  IntelliFresh Frontend Startup Script
echo ========================================
echo.

cd u1

echo Checking if node_modules exists...
if not exist "node_modules\" (
    echo Installing dependencies...
    call npm install
    echo Dependencies installed.
    echo.
)

echo.
echo ========================================
echo  Starting React Development Server...
echo ========================================
echo  App URL: http://localhost:3000
echo ========================================
echo.

call npm start

pause
