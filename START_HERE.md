# 🚀 START HERE - IntelliFresh Quick Launch

## ⚡ ONE COMMAND TO START EVERYTHING!

Choose your platform:

---

## 🪟 **WINDOWS**

### **Option 1: Batch File (Recommended)**
Simply **double-click** this file:
```
start_all.bat
```

### **Option 2: PowerShell**
Right-click `start_all.ps1` → **Run with PowerShell**

Or in PowerShell terminal:
```powershell
.\start_all.ps1
```

---

## 🍎 **macOS / 🐧 LINUX**

### **Step 1: Make script executable (first time only)**
```bash
chmod +x start_all.sh
```

### **Step 2: Run the script**
```bash
./start_all.sh
```

Or:
```bash
bash start_all.sh
```

---

## 📋 **WHAT HAPPENS WHEN YOU RUN THE SCRIPT?**

### **Two new windows/terminals will open automatically:**

**Window 1: Backend Server**
```
╔══════════════════════════════════════════════════════════════╗
║              IntelliFresh Backend Server                     ║
╚══════════════════════════════════════════════════════════════╝

✅ Backend Ready!
Server URL: http://localhost:8000
API Docs: http://localhost:8000/docs

Keep this window open!
```

**Window 2: Frontend App**
```
╔══════════════════════════════════════════════════════════════╗
║              IntelliFresh Frontend App                       ║
╚══════════════════════════════════════════════════════════════╝

✅ Frontend Ready!
App URL: http://localhost:3000
Browser will open automatically

Keep this window open!
```

### **Your browser will automatically open to:**
```
http://localhost:3000
```

---

## ✅ **VERIFICATION CHECKLIST**

After running the script, verify:

- [ ] Two new windows/terminals opened
- [ ] Backend window shows: "Started server process"
- [ ] Frontend window shows: "Compiled successfully!"
- [ ] Browser opened to http://localhost:3000
- [ ] Website loads correctly
- [ ] No error messages in either window

---

## 🎯 **USING THE APPLICATION**

Once both servers are running:

1. **Navigate to Scanner page** (click "Scan" in navigation)
2. **Select fruit type** from dropdown (apple, banana, etc.)
3. **Upload an image** of the fruit
4. **Click "OK"** to analyze
5. **View results** on Output page

---

## 🛑 **HOW TO STOP**

### **Windows:**
- Close both terminal windows, or
- Press `Ctrl+C` in each window

### **macOS/Linux:**
- Close both terminal windows, or
- Press `Ctrl+C` in each terminal

---

## 🐛 **TROUBLESHOOTING**

### **Script won't run?**

**Windows:**
```cmd
# If start_all.bat doesn't work, try:
start_backend.bat
# Wait 10 seconds, then in new terminal:
start_frontend.bat
```

**PowerShell Execution Policy Error:**
```powershell
# Run this once:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try again:
.\start_all.ps1
```

**Mac/Linux:**
```bash
# Make sure it's executable:
chmod +x start_all.sh

# Try running directly:
bash start_all.sh
```

### **Port already in use?**

**Backend (Port 8000):**
```bash
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9
```

**Frontend (Port 3000):**
```bash
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:3000 | xargs kill -9
```

### **Dependencies not installing?**

**Python (Backend):**
```bash
cd backend
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

**Node.js (Frontend):**
```bash
cd u1
npm install
```

### **Still not working?**

Use manual startup:

**Terminal 1:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
python main.py
```

**Terminal 2:**
```bash
cd u1
npm install
npm start
```

---

## 📊 **WHAT EACH SCRIPT DOES**

### **start_all.bat / start_all.ps1 / start_all.sh**
- ✅ Checks if virtual environment exists (creates if needed)
- ✅ Installs Python dependencies
- ✅ Starts backend server in new window
- ✅ Waits 5 seconds for backend to initialize
- ✅ Checks if node_modules exists (installs if needed)
- ✅ Starts frontend server in new window
- ✅ Opens browser automatically

### **All automated - just one click/command!**

---

## 🎓 **FIRST TIME SETUP**

If this is your first time running:

### **Required Software:**
- ✅ Python 3.8+ → [Download](https://www.python.org/downloads/)
- ✅ Node.js 16+ → [Download](https://nodejs.org/)

### **Verify Installation:**
```bash
python --version   # Should show 3.8 or higher
node --version     # Should show 16 or higher
npm --version      # Should show 8 or higher
```

### **Then run the unified script!**

---

## 📚 **MORE DOCUMENTATION**

- **QUICKSTART.md** - Quick start guide with manual setup
- **README.md** - Complete project documentation
- **ARCHITECTURE.md** - Technical architecture details
- **SETUP_CHECKLIST.md** - Detailed testing checklist
- **PROJECT_SUMMARY.txt** - Visual project summary

---

## 💡 **PRO TIPS**

### **Quick Commands:**

```bash
# One command startup (Windows):
start_all.bat

# One command startup (Mac/Linux):
./start_all.sh

# Access points:
http://localhost:3000      # Frontend App
http://localhost:8000      # Backend API
http://localhost:8000/docs # API Documentation
```

### **What to do after startup:**
1. Wait for both windows to show "Ready"
2. Browser opens automatically
3. Click "Scan" in navigation
4. Upload fruit image
5. See instant results!

---

## 🎉 **THAT'S IT!**

**One command starts everything. Just run:**

- **Windows:** `start_all.bat` (double-click)
- **Mac/Linux:** `./start_all.sh`

**Happy Fruit Scanning! 🍎🍌🍊**

---

## 📞 **NEED HELP?**

Check these files in order:
1. This file (START_HERE.md)
2. QUICKSTART.md
3. SETUP_CHECKLIST.md
4. README.md

All questions answered in the documentation! 📖
