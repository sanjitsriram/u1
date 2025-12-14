# 🚀 IntelliFresh Setup & Testing Checklist

Use this checklist to ensure everything is working correctly.

## ✅ Pre-Flight Check

### System Requirements
- [ ] Python 3.8+ installed (`python --version`)
- [ ] Node.js 16+ installed (`node --version`)
- [ ] npm installed (`npm --version`)
- [ ] Git installed (optional) (`git --version`)

### Project Files
- [ ] `backend/main.py` exists
- [ ] `backend/a1.py` exists
- [ ] `backend/requirements.txt` exists
- [ ] `u1/src/components/Scanner.js` exists
- [ ] `u1/src/pages/Output.js` exists
- [ ] `u1/package.json` exists

## 🔧 Backend Setup

### Step 1: Navigate to Backend
```bash
cd backend
```
- [ ] Confirmed in backend directory

### Step 2: Create Virtual Environment (First Time Only)
```bash
python -m venv venv
```
- [ ] Virtual environment created (venv folder exists)

### Step 3: Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```
**Mac/Linux:**
```bash
source venv/bin/activate
```
- [ ] Virtual environment activated (see `(venv)` in prompt)

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```
Expected packages:
- [ ] fastapi
- [ ] uvicorn
- [ ] python-multipart
- [ ] opencv-python
- [ ] tensorflow
- [ ] numpy
- [ ] pandas
- [ ] scikit-learn
- [ ] joblib

**Note:** This may take 5-10 minutes depending on your internet speed.

### Step 5: Start Backend Server
```bash
python main.py
```
Expected output:
- [ ] "🚀 Starting IntelliFresh FastAPI Server..."
- [ ] "INFO: Started server process"
- [ ] "INFO: Application startup complete"
- [ ] Server accessible at http://localhost:8000

### Step 6: Verify Backend
Open new terminal/browser and test:
- [ ] http://localhost:8000 shows `{"status": "online", ...}`
- [ ] http://localhost:8000/docs shows API documentation
- [ ] No error messages in backend terminal

**Keep this terminal window open!**

---

## 🎨 Frontend Setup

### Step 1: Navigate to Frontend (New Terminal)
```bash
cd u1
```
- [ ] Confirmed in u1 directory

### Step 2: Install Dependencies (First Time Only)
```bash
npm install
```
Expected output:
- [ ] Installing dependencies...
- [ ] node_modules folder created
- [ ] No major errors (warnings are okay)

### Step 3: Start Development Server
```bash
npm start
```
Expected output:
- [ ] "Compiled successfully!"
- [ ] Browser opens automatically to http://localhost:3000
- [ ] React app loads without errors

### Step 4: Verify Frontend
- [ ] Header with "IntelliFresh" logo visible
- [ ] Navigation menu visible (Home, Scan, Sensors, etc.)
- [ ] No console errors (F12 to check)
- [ ] Page loads correctly

**Keep this terminal window open!**

---

## 🧪 Functional Testing

### Test 1: Navigation
- [ ] Click "Home" - home page loads
- [ ] Click "Scan" - scanner page loads
- [ ] Click "Sensors" - sensors page loads
- [ ] Click "Working" - working page loads
- [ ] Click "Contact" - contact page loads

### Test 2: Scanner Component
On the Scanner page:
- [ ] Scanner icon visible
- [ ] "Upload Image" button visible
- [ ] Fruit selector dropdown visible
- [ ] "OK" button visible

### Test 3: Image Upload
- [ ] Click "Upload Image" button
- [ ] File picker opens
- [ ] Select an image file
- [ ] File name appears below upload button
- [ ] "OK" button is clickable

### Test 4: Fruit Selection
- [ ] Click fruit dropdown
- [ ] All 25 fruits listed:
  - [ ] apple, banana, tomato, orange, grapes
  - [ ] pear, strawberry, mango, papaya, pineapple
  - [ ] avocado, kiwi, watermelon, cantaloupe, peach
  - [ ] plum, pomegranate, cherry, lemon, lime
  - [ ] guava, coconut, lychee, apricot, fig
- [ ] Can select different fruits

### Test 5: End-to-End Analysis
- [ ] Upload a fruit image (any image works)
- [ ] Select matching fruit type from dropdown
- [ ] Click "OK" button
- [ ] "Analyzing..." text appears
- [ ] Redirected to Output page
- [ ] Uploaded image displayed
- [ ] Sensor readings shown (MQ135, MQ3, Temp, Humidity)
- [ ] Freshness status displayed (FRESH/PARTIAL/SPOILED)
- [ ] Shelf life estimate shown
- [ ] Summary box shows all details

### Test 6: Backend Connection
Check backend terminal while testing:
- [ ] POST request logged: `POST /api/analyze`
- [ ] Status code: 200
- [ ] No error messages

### Test 7: Error Handling
Stop backend server (Ctrl+C), then in frontend:
- [ ] Upload image and click OK
- [ ] Error alert appears: "Error connecting to backend..."
- [ ] Frontend doesn't crash

**Restart backend before continuing**

---

## 🔬 API Testing

### Test 1: Health Check
Open browser or use curl:
```bash
curl http://localhost:8000/
```
- [ ] Returns JSON: `{"status": "online", "service": "IntelliFresh API", ...}`

### Test 2: API Documentation
- [ ] Open http://localhost:8000/docs
- [ ] Swagger UI loads
- [ ] Three endpoints visible:
  - [ ] GET /
  - [ ] POST /api/analyze
  - [ ] GET /api/fruits

### Test 3: Get Fruits List
```bash
curl http://localhost:8000/api/fruits
```
- [ ] Returns JSON with 25 fruits
- [ ] "count": 25 present

### Test 4: API Analyze (if you have test image)
Using Python test script:
```bash
cd backend
python test_api.py path/to/image.jpg apple
```
- [ ] Backend status check passes
- [ ] Fruits list displays
- [ ] Image analysis completes
- [ ] Results printed with sensor readings
- [ ] Freshness classification shown

---

## 📊 Output Verification

### Expected Output Page Elements:

**Top Section:**
- [ ] Uploaded image displayed
- [ ] "Analysis Results for [Fruit]" title
- [ ] MQ135 reading with description
- [ ] MQ3 reading with description
- [ ] Temperature reading with description
- [ ] Humidity reading with description
- [ ] Final Freshness status (color-coded)
- [ ] Shelf life estimate

**Bottom Left Section:**
- [ ] MQ135 sensor box with value
- [ ] MQ3 sensor box with value
- [ ] Final Freshness box

**Bottom Right Section:**
- [ ] Temperature box
- [ ] Humidity box
- [ ] Summary box with complete details

### Color Coding:
- [ ] FRESH = Green text
- [ ] PARTIAL = Orange/Yellow text
- [ ] SPOILED = Red text

---

## 🐛 Troubleshooting Checklist

### Backend Issues

**Port 8000 already in use:**
```bash
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9
```
- [ ] Port freed
- [ ] Backend restarts successfully

**Module not found:**
- [ ] Virtual environment activated?
- [ ] Run `pip install -r requirements.txt` again
- [ ] Check Python version >= 3.8

**TensorFlow issues:**
- [ ] System compatible with TensorFlow?
- [ ] Try: `pip install tensorflow-cpu` (lighter version)
- [ ] Backend works in sensor-only mode even without TensorFlow

### Frontend Issues

**Port 3000 already in use:**
- [ ] Stop other React apps
- [ ] Or use different port when prompted

**npm install errors:**
- [ ] Delete node_modules folder
- [ ] Delete package-lock.json
- [ ] Run `npm install` again

**Blank page:**
- [ ] Check browser console (F12)
- [ ] Check if backend is running
- [ ] Hard refresh (Ctrl+Shift+R)

**CORS errors:**
- [ ] Backend running on port 8000?
- [ ] Frontend running on port 3000?
- [ ] Check backend CORS settings in main.py

---

## ✨ Success Indicators

You know everything is working when:

✅ Backend terminal shows:
```
INFO:     Started server process
INFO:     Application startup complete
INFO:     Uvicorn running on http://0.0.0.0:8000
```

✅ Frontend terminal shows:
```
Compiled successfully!
webpack compiled with 0 errors
```

✅ You can:
1. Upload an image on Scanner page
2. Select a fruit type
3. Click OK and see "Analyzing..."
4. View detailed results on Output page
5. See realistic sensor values
6. See freshness classification
7. See shelf life estimate

✅ No errors in:
- Backend terminal
- Frontend terminal
- Browser console (F12)

---

## 🎉 Final Verification

Complete End-to-End Test:
- [ ] Backend running on port 8000 ✓
- [ ] Frontend running on port 3000 ✓
- [ ] Can navigate between pages ✓
- [ ] Can upload image ✓
- [ ] Can select fruit type ✓
- [ ] Analysis completes successfully ✓
- [ ] Results display correctly ✓
- [ ] All sensor values shown ✓
- [ ] Freshness status displayed ✓
- [ ] Shelf life calculated ✓

**If all checks pass: 🎊 CONGRATULATIONS! System is fully operational!**

---

## 📝 Notes

- Keep both terminal windows open while using the app
- Backend must start before frontend for proper initialization
- First run may take longer due to dependency installation
- Model files are optional; system works without trained model
- Sensor values are auto-generated if not provided

## 🆘 Need Help?

1. Check `README.md` for detailed documentation
2. Check `QUICKSTART.md` for quick start instructions
3. Check `ARCHITECTURE.md` for technical details
4. Check backend terminal for error messages
5. Check browser console (F12) for frontend errors

---

**Happy Testing! 🚀🍎🍌🍊**
