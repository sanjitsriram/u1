# IntelliFresh - PowerShell Unified Startup Script
# This script starts both backend and frontend in parallel

Write-Host ""
Write-Host "╔══════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║            IntelliFresh - One Command Startup                ║" -ForegroundColor Cyan
Write-Host "╚══════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting both Backend and Frontend..." -ForegroundColor Yellow
Write-Host ""

# Get script directory
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path

# Start Backend in new PowerShell window
Write-Host "[1/2] Starting Backend Server..." -ForegroundColor Green
$backendScript = @"
Set-Location '$scriptPath\backend'
Write-Host '╔══════════════════════════════════════════════════════════════╗' -ForegroundColor Cyan
Write-Host '║              IntelliFresh Backend Server                     ║' -ForegroundColor Cyan
Write-Host '╚══════════════════════════════════════════════════════════════╝' -ForegroundColor Cyan
Write-Host ''

if (-not (Test-Path 'venv')) {
    Write-Host 'Creating virtual environment...' -ForegroundColor Yellow
    python -m venv venv
}

Write-Host 'Activating virtual environment...' -ForegroundColor Yellow
.\venv\Scripts\Activate.ps1

python check_dependencies.py
if ($LASTEXITCODE -ne 0) {
    pip install -q -r requirements.txt
    Write-Host ''
}

Write-Host ''
Write-Host '✅ Backend Ready!' -ForegroundColor Green
Write-Host 'Server URL: http://localhost:8000' -ForegroundColor Cyan
Write-Host 'API Docs: http://localhost:8000/docs' -ForegroundColor Cyan
Write-Host ''
Write-Host 'Keep this window open!' -ForegroundColor Yellow
Write-Host ''

python main.py
"@

Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendScript

# Wait for backend to initialize
Write-Host "Waiting for backend to initialize..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

# Start Frontend in new PowerShell window
Write-Host "[2/2] Starting Frontend Server..." -ForegroundColor Green
$frontendScript = @"
Set-Location '$scriptPath\u1'
Write-Host '╔══════════════════════════════════════════════════════════════╗' -ForegroundColor Cyan
Write-Host '║              IntelliFresh Frontend App                       ║' -ForegroundColor Cyan
Write-Host '╚══════════════════════════════════════════════════════════════╝' -ForegroundColor Cyan
Write-Host ''

if (-not (Test-Path 'node_modules')) {
    Write-Host 'Installing dependencies...' -ForegroundColor Yellow
    npm install
}

Write-Host ''
Write-Host '✅ Frontend Ready!' -ForegroundColor Green
Write-Host 'App URL: http://localhost:3000' -ForegroundColor Cyan
Write-Host 'Browser will open automatically' -ForegroundColor Cyan
Write-Host ''
Write-Host 'Keep this window open!' -ForegroundColor Yellow
Write-Host ''

npm start
"@

Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendScript

Write-Host ""
Write-Host "╔══════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                 Both Servers Started! ✅                      ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""
Write-Host "Two new windows opened:" -ForegroundColor Yellow
Write-Host "  1. Backend Server (http://localhost:8000)" -ForegroundColor White
Write-Host "  2. Frontend App (http://localhost:3000)" -ForegroundColor White
Write-Host ""
Write-Host "Browser will open automatically at http://localhost:3000" -ForegroundColor Cyan
Write-Host ""
Write-Host "To stop the servers:" -ForegroundColor Yellow
Write-Host "  - Close both PowerShell windows" -ForegroundColor White
Write-Host "  - Or press Ctrl+C in each window" -ForegroundColor White
Write-Host ""
Write-Host "Press any key to close this window..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
