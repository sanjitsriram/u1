#!/bin/bash
# IntelliFresh - Bash Unified Startup Script (Mac/Linux)
# This script starts both backend and frontend in parallel

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║            IntelliFresh - One Command Startup                ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "Starting both Backend and Frontend..."
echo ""

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Function to start backend
start_backend() {
    cd "$SCRIPT_DIR/backend"
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║              IntelliFresh Backend Server                     ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
    
    if [ ! -d "venv" ]; then
        echo "Creating virtual environment..."
        python3 -m venv venv
    fi
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    python check_dependencies.py
    if [ $? -ne 0 ]; then
        pip install -q -r requirements.txt
        echo ""
    fi
    
    echo ""
    echo "✅ Backend Ready!"
    echo "Server URL: http://localhost:8000"
    echo "API Docs: http://localhost:8000/docs"
    echo ""
    echo "Keep this terminal open!"
    echo ""
    
    python main.py
}

# Function to start frontend
start_frontend() {
    # Wait for backend to start
    sleep 5
    
    cd "$SCRIPT_DIR/u1"
    echo "╔══════════════════════════════════════════════════════════════╗"
    echo "║              IntelliFresh Frontend App                       ║"
    echo "╚══════════════════════════════════════════════════════════════╝"
    echo ""
    
    if [ ! -d "node_modules" ]; then
        echo "Installing dependencies..."
        npm install
    fi
    
    echo ""
    echo "✅ Frontend Ready!"
    echo "App URL: http://localhost:3000"
    echo "Browser will open automatically"
    echo ""
    echo "Keep this terminal open!"
    echo ""
    
    npm start
}

# Start backend in background
echo "[1/2] Starting Backend Server..."
if command -v gnome-terminal &> /dev/null; then
    gnome-terminal -- bash -c "$(declare -f start_backend); start_backend; exec bash"
elif command -v xterm &> /dev/null; then
    xterm -e bash -c "$(declare -f start_backend); start_backend; exec bash" &
elif command -v osascript &> /dev/null; then
    # macOS
    osascript -e "tell app \"Terminal\" to do script \"cd '$SCRIPT_DIR' && bash -c '$(declare -f start_backend); start_backend'\""
else
    # Fallback: run in current terminal with tmux or screen if available
    echo "No terminal emulator found. Starting in current terminal..."
    start_backend &
    BACKEND_PID=$!
fi

echo "Waiting for backend to initialize..."
sleep 5

# Start frontend in new terminal
echo "[2/2] Starting Frontend Server..."
if command -v gnome-terminal &> /dev/null; then
    gnome-terminal -- bash -c "$(declare -f start_frontend); start_frontend; exec bash"
elif command -v xterm &> /dev/null; then
    xterm -e bash -c "$(declare -f start_frontend); start_frontend; exec bash" &
elif command -v osascript &> /dev/null; then
    # macOS
    osascript -e "tell app \"Terminal\" to do script \"cd '$SCRIPT_DIR' && bash -c '$(declare -f start_frontend); start_frontend'\""
else
    # Fallback
    start_frontend &
    FRONTEND_PID=$!
fi

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║                 Both Servers Started! ✅                      ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "Two new terminals opened:"
echo "  1. Backend Server (http://localhost:8000)"
echo "  2. Frontend App (http://localhost:3000)"
echo ""
echo "Browser will open automatically at http://localhost:3000"
echo ""
echo "To stop the servers:"
echo "  - Close both terminal windows"
echo "  - Or press Ctrl+C in each terminal"
echo ""
echo "Press Enter to close this terminal..."
read
