# 🚀 Quick Start Guide - IntelliFresh

## For Windows Users (Easiest Method)

### Step 1: Start Backend
Double-click `start_backend.bat`

This will:
- Create a virtual environment (if needed)
- Install all Python dependencies
- Start the FastAPI server on port 8000

**Keep this window open!**

### Step 2: Start Frontend
Double-click `start_frontend.bat`

This will:
- Install Node.js dependencies (if needed)
- Start the React app on port 3000
- Open your browser automatically

### Step 3: Use the Application

1. Click "Scan" in the navigation menu
2. Select a fruit type from the dropdown
3. Upload an image of the fruit
4. Click "OK"
5. View the analysis results!

---

## Manual Setup (All Platforms)

### Backend (Terminal 1)

```bash
# Navigate to backend
cd backend

# Create virtual environment (first time only)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start server
python main.py
```

**Backend will be running at: http://localhost:8000**

### Frontend (Terminal 2)

```bash
# Navigate to frontend
cd u1

# Install dependencies (first time only)
npm install

# Start development server
npm start
```

**Frontend will open at: http://localhost:3000**

---

## Testing the API

You can test the backend API directly:

1. **Open API Documentation:**
   Visit: http://localhost:8000/docs

2. **Test the /api/analyze endpoint:**
   - Click on "POST /api/analyze"
   - Click "Try it out"
   - Upload an image
   - Select a fruit name (e.g., "apple")
   - Click "Execute"

---

## Example Request using cURL

```bash
curl -X POST "http://localhost:8000/api/analyze" \
  -F "image=@path/to/your/fruit.jpg" \
  -F "fruit=apple"
```

---

## Example Request using Python

```python
import requests

url = "http://localhost:8000/api/analyze"
files = {"image": open("fruit.jpg", "rb")}
data = {"fruit": "apple"}

response = requests.post(url, files=files, data=data)
print(response.json())
```

---

## Troubleshooting

### Port Already in Use

**Backend (Port 8000):**
```bash
# Find and kill process on Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# On Mac/Linux:
lsof -ti:8000 | xargs kill -9
```

**Frontend (Port 3000):**
```bash
# Find and kill process on Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# On Mac/Linux:
lsof -ti:3000 | xargs kill -9
```

### Module Not Found Errors

Make sure you're in the correct directory and virtual environment is activated:

```bash
# Backend
cd backend
venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Frontend
cd u1
npm install
```

### CORS Errors

Make sure both backend and frontend are running on the correct ports:
- Backend: http://localhost:8000
- Frontend: http://localhost:3000

### Image Upload Fails

1. Check that backend is running (visit http://localhost:8000)
2. Check browser console for errors (F12)
3. Ensure image file is valid (JPEG, PNG)
4. File size should be reasonable (< 10MB)

---

## What Happens Behind the Scenes?

1. **Frontend (Scanner.js):**
   - User uploads image and selects fruit type
   - Creates FormData with image and fruit name
   - Sends POST request to backend

2. **Backend (main.py):**
   - Receives image and fruit type
   - Saves image temporarily
   - Generates or uses provided sensor values
   - Processes image through ML model (if available)
   - Combines model + sensor predictions
   - Returns JSON response

3. **Frontend (Output.js):**
   - Receives analysis data
   - Displays image and results
   - Shows sensor readings, freshness, and shelf life

---

## Next Steps

- **Try different fruits:** Upload images of different fruits
- **Explore the API:** Visit http://localhost:8000/docs
- **Train the model:** See README.md for training instructions
- **Customize:** Modify thresholds in `backend/a1.py`

---

**Need Help?** Check the full README.md for detailed documentation.

**Happy Scanning! 🍎🍌🍊**
