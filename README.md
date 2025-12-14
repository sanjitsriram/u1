# IntelliFresh - AI-Powered Fruit Freshness Detection System

A full-stack application that uses machine learning and sensor data to analyze fruit freshness. The system combines image analysis with environmental sensor readings (MQ135, MQ3, DHT22) to provide accurate freshness assessments.

## 🏗️ Architecture

```
┌─────────────────┐         ┌──────────────────┐         ┌─────────────────┐
│  React Frontend │ ──────> │  FastAPI Backend │ ──────> │  ML Model (TF)  │
│   (Port 3000)   │ <────── │   (Port 8000)    │ <────── │  + Sensors Data │
└─────────────────┘         └──────────────────┘         └─────────────────┘
```

## 📁 Project Structure

```
u1/
├── backend/
│   ├── main.py              # FastAPI server
│   ├── a1.py                # ML model & inference logic
│   ├── requirements.txt     # Python dependencies
│   └── data/                # Training data (optional)
│       ├── images/
│       └── labels_sensors.csv
├── u1/                      # React frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── Scanner.js   # Image upload component
│   │   │   └── ...
│   │   ├── pages/
│   │   │   ├── Output.js    # Results display
│   │   │   └── ...
│   │   └── App.js
│   └── package.json
└── README.md
```

## 🚀 Setup Instructions

### Prerequisites

- **Python 3.8+** (for backend)
- **Node.js 16+** and npm (for frontend)
- **Git** (optional)

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # Activate on Windows:
   venv\Scripts\activate
   
   # Activate on macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the FastAPI server:**
   ```bash
   python main.py
   ```
   
   The server will start at: `http://localhost:8000`
   
   API documentation available at: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd u1
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```
   
   The app will open at: `http://localhost:3000`

## 🎯 Usage Flow

1. **Open the application** at `http://localhost:3000`

2. **Navigate to Scanner page** (click "Scan" in the navigation)

3. **Select fruit type** from the dropdown menu (25 fruits supported)

4. **Upload an image** of the fruit using the "Upload Image" button

5. **Click "OK"** to send the image to the backend for analysis

6. **View results** on the Output page:
   - Sensor readings (MQ135, MQ3, Temperature, Humidity)
   - Freshness classification (Fresh/Partial/Spoiled)
   - Estimated shelf life
   - AI model predictions (if model is trained)

## 🔬 Supported Fruits

The system supports 25 different fruits with specific thresholds for each:

- Apple, Banana, Tomato, Orange, Grapes
- Pear, Strawberry, Mango, Papaya, Pineapple
- Avocado, Kiwi, Watermelon, Cantaloupe, Peach
- Plum, Pomegranate, Cherry, Lemon, Lime
- Guava, Coconut, Lychee, Apricot, Fig

## 📊 API Endpoints

### `POST /api/analyze`

Analyzes fruit freshness from uploaded image.

**Request:**
- `image`: Image file (multipart/form-data)
- `fruit`: Fruit name (string)
- `mq135`: MQ135 sensor reading (optional, float)
- `mq3`: MQ3 sensor reading (optional, float)
- `temperature`: Temperature in °C (optional, float)
- `humidity`: Humidity percentage (optional, float)

**Response:**
```json
{
  "success": true,
  "fruit": "apple",
  "sensor_readings": {
    "mq135": 102.4,
    "mq3": 14.8,
    "temperature": 24.1,
    "humidity": 59
  },
  "final_category": "fresh",
  "shelf_life_days": 10.0,
  "descriptions": {
    "mq135": "102.4 → Normal VOC level",
    "mq3": "14.8 → Low ethanol emission",
    "temperature": "24.1°C → Within ideal range",
    "humidity": "59% → Optimal for storage",
    "freshness": "FRESH",
    "shelf_life": "10-12 days (under proper storage)"
  }
}
```

### `GET /api/fruits`

Returns list of supported fruits.

### `GET /`

Health check endpoint.

## 🧠 ML Model (Optional)

The system can work in two modes:

1. **Sensor-only mode** (default): Uses sensor thresholds for classification
2. **ML-enhanced mode**: Combines CNN image analysis with sensor data

### Training the Model

If you have training data:

```bash
cd backend
python a1.py --mode train --img_dir data/images --csv data/labels_sensors.csv
```

This will create:
- `intellifresh_multibranch.h5` (trained model)
- `label_encoder.joblib` (label encoder)
- `sensor_scaler.joblib` (sensor scaler)

## 🛠️ Technologies Used

### Backend
- **FastAPI**: Modern, fast web framework
- **TensorFlow/Keras**: Deep learning framework
- **OpenCV**: Image processing
- **scikit-learn**: Data preprocessing
- **Uvicorn**: ASGI server

### Frontend
- **React 19**: UI framework
- **React Router**: Navigation
- **CSS3**: Styling

## 🐛 Troubleshooting

### Backend not connecting
- Ensure FastAPI server is running on port 8000
- Check if port is not blocked by firewall
- Verify CORS settings in `main.py`

### Frontend CORS errors
- Make sure backend is running before starting frontend
- Check that backend URL in `Scanner.js` matches your setup

### Model not loading
- If model files don't exist, system will use sensor-only mode
- Train model or ensure model files are in backend directory

## 📝 Notes

- If sensor values are not provided, the system generates realistic synthetic values based on fruit type
- The system uses threshold-based classification even without a trained ML model
- For production use, consider:
  - Adding authentication
  - Using environment variables for configuration
  - Deploying with Docker
  - Adding error logging and monitoring

## 📄 License

This project is for educational and research purposes.

## 👥 Contributors

IntelliFresh Development Team

---

**Happy Fruit Scanning! 🍎🍌🍊**
