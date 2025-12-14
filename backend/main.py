"""
FastAPI Backend for IntelliFresh - Fruit Freshness Detection
Handles image upload and ML inference with sensor data
"""

from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
import cv2
import numpy as np
import tensorflow as tf
import joblib
from pathlib import Path
import tempfile

# Import functions from a1.py
import sys
sys.path.append(os.path.dirname(__file__))
from a1 import (
    load_and_preprocess_image,
    sensor_to_category,
    fuse_model_with_sensors,
    IMG_SIZE,
    MODEL_PATH,
    LABEL_ENCODER_PATH,
    SENSOR_SCALER_PATH,
    sample_sensor_values
)

app = FastAPI(title="IntelliFresh API", version="1.0.0")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for model artifacts
model = None
label_encoder = None
sensor_scaler = None

@app.on_event("startup")
async def load_model_artifacts():
    """Load ML model and artifacts on startup"""
    global model, label_encoder, sensor_scaler
    try:
        if os.path.exists(MODEL_PATH):
            model = tf.keras.models.load_model(MODEL_PATH)
            print(f"✓ Model loaded from {MODEL_PATH}")
        else:
            print(f"⚠ Model not found at {MODEL_PATH}")
        
        if os.path.exists(LABEL_ENCODER_PATH):
            label_encoder = joblib.load(LABEL_ENCODER_PATH)
            print(f"✓ Label encoder loaded")
        else:
            print(f"⚠ Label encoder not found")
        
        if os.path.exists(SENSOR_SCALER_PATH):
            sensor_scaler = joblib.load(SENSOR_SCALER_PATH)
            print(f"✓ Sensor scaler loaded")
        else:
            print(f"⚠ Sensor scaler not found")
    except Exception as e:
        print(f"❌ Error loading model artifacts: {e}")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "IntelliFresh API",
        "model_loaded": model is not None
    }

@app.post("/api/analyze")
async def analyze_fruit(
    image: UploadFile = File(...),
    fruit: str = Form(...),
    mq135: float = Form(None),
    mq3: float = Form(None),
    temperature: float = Form(None),
    humidity: float = Form(None)
):
    """
    Analyze fruit freshness from uploaded image and sensor data
    
    Parameters:
    - image: Uploaded fruit image file
    - fruit: Fruit name (e.g., apple, banana, tomato)
    - mq135: MQ135 sensor reading (optional, will generate if not provided)
    - mq3: MQ3 sensor reading (optional)
    - temperature: Temperature in Celsius (optional)
    - humidity: Humidity percentage (optional)
    
    Returns:
    - Freshness analysis with sensor readings and predictions
    """
    temp_file = None
    try:
        # Validate fruit name
        fruit_lower = fruit.lower()
        
        # Save uploaded image to temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.jpg')
        contents = await image.read()
        temp_file.write(contents)
        temp_file.close()
        
        # Generate sensor values if not provided
        if mq135 is None or mq3 is None or temperature is None or humidity is None:
            mq135_gen, mq3_gen, temp_gen, hum_gen = sample_sensor_values(fruit_lower, "fresh")
            mq135 = mq135 if mq135 is not None else mq135_gen
            mq3 = mq3 if mq3 is not None else mq3_gen
            temperature = temperature if temperature is not None else temp_gen
            humidity = humidity if humidity is not None else hum_gen
        
        # Sensor-based prediction
        sensor_cat, sensor_scores = sensor_to_category(fruit_lower, mq135, mq3, temperature, humidity)
        
        result = {
            "success": True,
            "fruit": fruit_lower,
            "sensor_readings": {
                "mq135": round(mq135, 2),
                "mq3": round(mq3, 2),
                "temperature": round(temperature, 2),
                "humidity": round(humidity, 2)
            },
            "sensor_category": sensor_cat,
            "sensor_scores": sensor_scores,
            "model_category": None,
            "final_category": sensor_cat,
            "confidence": 0.0,
            "shelf_life_days": 0.0,
            "reason": ""
        }
        
        # ML Model prediction if available
        if model is not None and label_encoder is not None:
            # Load and preprocess image
            img = load_and_preprocess_image(temp_file.name, IMG_SIZE)
            img_batch = np.expand_dims(img, axis=0)
            
            # Prepare sensor data
            sensor_vec = np.array([[mq135, mq3, temperature, humidity]], dtype=float)
            if sensor_scaler is not None:
                sensor_scaled = sensor_scaler.transform(sensor_vec)
            else:
                sensor_scaled = sensor_vec
            
            # Predict
            class_prob, shelf_pred = model.predict(
                {"image": img_batch, "sensors": sensor_scaled},
                verbose=0
            )
            
            # Get predicted class
            class_idx = int(np.argmax(class_prob[0]))
            try:
                model_label = label_encoder.inverse_transform([class_idx])[0]
            except:
                idx_to_label = ["fresh", "partial", "spoiled"]
                model_label = idx_to_label[class_idx]
            
            result["model_category"] = model_label
            result["confidence"] = float(class_prob[0][class_idx])
            
            # Fuse model predictions with sensor data
            adjusted = fuse_model_with_sensors(
                model_label,
                class_prob[0],
                float(shelf_pred[0][0]),
                fruit_lower,
                mq135,
                mq3,
                temperature,
                humidity
            )
            
            result["final_category"] = adjusted["adjusted_label"]
            result["shelf_life_days"] = round(adjusted["adjusted_shelf_days"], 1)
            result["reason"] = adjusted["reason"]
            result["model_probabilities"] = {
                "fresh": float(class_prob[0][0]) if len(class_prob[0]) > 0 else 0,
                "partial": float(class_prob[0][1]) if len(class_prob[0]) > 1 else 0,
                "spoiled": float(class_prob[0][2]) if len(class_prob[0]) > 2 else 0
            }
        else:
            # Fallback: sensor-only decision
            result["reason"] = "Model not available; sensor-only prediction"
            # Estimate shelf life based on sensor category
            if sensor_cat == "fresh":
                result["shelf_life_days"] = 10.0
            elif sensor_cat == "partial":
                result["shelf_life_days"] = 4.0
            else:
                result["shelf_life_days"] = 1.0
        
        # Generate human-readable descriptions
        result["descriptions"] = generate_descriptions(result)
        
        return JSONResponse(content=result)
    
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": str(e),
                "message": "Error processing image"
            }
        )
    
    finally:
        # Cleanup temporary file
        if temp_file and os.path.exists(temp_file.name):
            try:
                os.unlink(temp_file.name)
            except:
                pass

def generate_descriptions(result):
    """Generate human-readable descriptions for sensor readings"""
    descriptions = {}
    
    # MQ135 description
    mq135 = result["sensor_readings"]["mq135"]
    if mq135 < 120:
        descriptions["mq135"] = f"{mq135} → Normal VOC level"
    elif mq135 < 220:
        descriptions["mq135"] = f"{mq135} → Elevated VOC level"
    else:
        descriptions["mq135"] = f"{mq135} → High VOC level (decay gases detected)"
    
    # MQ3 description
    mq3 = result["sensor_readings"]["mq3"]
    if mq3 < 20:
        descriptions["mq3"] = f"{mq3} → Low ethanol emission"
    elif mq3 < 50:
        descriptions["mq3"] = f"{mq3} → Moderate ethanol emission"
    else:
        descriptions["mq3"] = f"{mq3} → High ethanol emission (fermentation detected)"
    
    # Temperature description
    temp = result["sensor_readings"]["temperature"]
    if temp < 20:
        descriptions["temperature"] = f"{temp}°C → Cool temperature"
    elif temp < 26:
        descriptions["temperature"] = f"{temp}°C → Within ideal range"
    else:
        descriptions["temperature"] = f"{temp}°C → Warm temperature"
    
    # Humidity description
    hum = result["sensor_readings"]["humidity"]
    if hum < 50:
        descriptions["humidity"] = f"{hum}% → Low humidity"
    elif hum < 70:
        descriptions["humidity"] = f"{hum}% → Optimal for storage"
    else:
        descriptions["humidity"] = f"{hum}% → High humidity"
    
    # Freshness description
    category = result["final_category"].upper()
    descriptions["freshness"] = category
    
    # Shelf life description
    days = result["shelf_life_days"]
    if days > 7:
        descriptions["shelf_life"] = f"{int(days)}-{int(days)+2} days (under proper storage)"
    elif days > 3:
        descriptions["shelf_life"] = f"{int(days)}-{int(days)+1} days (consume soon)"
    else:
        descriptions["shelf_life"] = f"{int(days)} day(s) (consume immediately)"
    
    return descriptions

@app.get("/api/fruits")
async def get_supported_fruits():
    """Get list of supported fruit types"""
    from a1 import THRESHOLDS
    return {
        "fruits": list(THRESHOLDS.keys()),
        "count": len(THRESHOLDS)
    }

if __name__ == "__main__":
    print("🚀 Starting IntelliFresh FastAPI Server...")
    print("📡 Server will be available at: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
