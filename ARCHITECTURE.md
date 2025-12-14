# IntelliFresh Architecture & Data Flow

## System Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INTERACTION                            │
└─────────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    REACT FRONTEND (Port 3000)                       │
├─────────────────────────────────────────────────────────────────────┤
│  Components:                                                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │
│  │   Scanner    │  │   Sensors    │  │    Output    │             │
│  │  (Upload)    │  │ (Info Page)  │  │  (Results)   │             │
│  └──────────────┘  └──────────────┘  └──────────────┘             │
│                                                                     │
│  Data Flow:                                                         │
│  1. User uploads image + selects fruit type                        │
│  2. FormData sent via fetch API                                    │
│  3. Receives JSON response with analysis                           │
│  4. Displays results with formatting                               │
└─────────────────────────────────────────────────────────────────────┘
                                  │
                                  │ HTTP POST /api/analyze
                                  │ (multipart/form-data)
                                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                   FASTAPI BACKEND (Port 8000)                       │
├─────────────────────────────────────────────────────────────────────┤
│  Endpoints:                                                         │
│  ┌─────────────────────────────────────────────────────┐           │
│  │ POST /api/analyze                                   │           │
│  │ - Receives: image file, fruit name, sensors (opt)  │           │
│  │ - Returns: analysis results (JSON)                 │           │
│  └─────────────────────────────────────────────────────┘           │
│                                                                     │
│  Processing Pipeline:                                              │
│  1. Save uploaded image to temp file                               │
│  2. Generate/validate sensor values                                │
│  3. Load ML model artifacts (if available)                         │
│  4. Preprocess image (resize, normalize)                           │
│  5. Run inference through ML model                                 │
│  6. Apply sensor-based validation                                  │
│  7. Fuse predictions (model + sensors)                             │
│  8. Generate human-readable descriptions                           │
│  9. Return comprehensive JSON response                             │
└─────────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     ML INFERENCE ENGINE (a1.py)                     │
├─────────────────────────────────────────────────────────────────────┤
│  Components:                                                        │
│                                                                     │
│  ┌──────────────────────────────────────────────────────┐         │
│  │           Multi-Branch CNN Model                     │         │
│  │  ┌──────────────┐         ┌──────────────┐          │         │
│  │  │ Image Branch │         │ Sensor Branch│          │         │
│  │  │ (MobileNetV2)│         │  (Dense NN)  │          │         │
│  │  └──────┬───────┘         └──────┬───────┘          │         │
│  │         │                        │                  │         │
│  │         └────────┬───────────────┘                  │         │
│  │                  │                                  │         │
│  │          ┌───────▼────────┐                         │         │
│  │          │  Fusion Layer  │                         │         │
│  │          └───────┬────────┘                         │         │
│  │                  │                                  │         │
│  │        ┌─────────┴─────────┐                        │         │
│  │        │                   │                        │         │
│  │   ┌────▼─────┐      ┌─────▼──────┐                 │         │
│  │   │ Category │      │ Shelf Life │                 │         │
│  │   │ (3 class)│      │   (days)   │                 │         │
│  │   └──────────┘      └────────────┘                 │         │
│  └──────────────────────────────────────────────────────┘         │
│                                                                     │
│  Thresholds Database (25 Fruits):                                  │
│  ┌──────────────────────────────────────────────────────┐         │
│  │ Each fruit has specific ranges for:                 │         │
│  │ - MQ135 (VOC): [fresh_low, fresh_high, ...]        │         │
│  │ - MQ3 (Ethanol): [fresh_low, fresh_high, ...]      │         │
│  │ - Temperature: [ideal_low, ideal_high, ...]        │         │
│  │ - Humidity: [ideal_low, ideal_high, ...]           │         │
│  └──────────────────────────────────────────────────────┘         │
│                                                                     │
│  Decision Fusion Logic:                                            │
│  ┌──────────────────────────────────────────────────────┐         │
│  │ 1. Get ML model prediction (if available)           │         │
│  │ 2. Get sensor-based prediction (always)             │         │
│  │ 3. Compare predictions:                             │         │
│  │    - If sensor indicates worse state → override     │         │
│  │    - If model confidence high → use model           │         │
│  │    - Adjust shelf life based on decision            │         │
│  └──────────────────────────────────────────────────────┘         │
└─────────────────────────────────────────────────────────────────────┘
```

## Detailed Data Flow

### 1. Frontend → Backend (Request)

**Endpoint:** `POST http://localhost:8000/api/analyze`

**Request Format:**
```javascript
FormData {
  image: File (binary),
  fruit: "apple",
  mq135: 102.4 (optional),
  mq3: 14.8 (optional),
  temperature: 24.1 (optional),
  humidity: 59 (optional)
}
```

### 2. Backend Processing

```python
# Step 1: Receive and validate input
image_file = await request.file("image")
fruit_name = request.form("fruit")

# Step 2: Save to temporary file
temp_path = save_temp_file(image_file)

# Step 3: Generate sensor values (if not provided)
if sensors_missing:
    mq135, mq3, temp, hum = sample_sensor_values(fruit_name, "fresh")

# Step 4: Sensor-based classification
sensor_category, scores = sensor_to_category(fruit_name, mq135, mq3, temp, hum)

# Step 5: ML model inference (if available)
if model_loaded:
    img = preprocess_image(temp_path)
    sensors = scale_sensors([mq135, mq3, temp, hum])
    
    predictions = model.predict({
        "image": img,
        "sensors": sensors
    })
    
    model_category = decode_prediction(predictions[0])
    shelf_life = predictions[1]

# Step 6: Fusion (combine model + sensors)
final_result = fuse_predictions(model_category, sensor_category, ...)

# Step 7: Generate descriptions
descriptions = generate_human_readable(final_result)

# Step 8: Return JSON
return JSONResponse(final_result)
```

### 3. Backend → Frontend (Response)

**Response Format:**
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
  "sensor_category": "fresh",
  "sensor_scores": {
    "fresh": 3,
    "partial": 0,
    "spoiled": 0
  },
  "model_category": "fresh",
  "final_category": "fresh",
  "confidence": 0.92,
  "shelf_life_days": 10.5,
  "reason": "No override (sensor_cat=fresh, sensor_scores={'fresh': 3, 'partial': 0, 'spoiled': 0})",
  "descriptions": {
    "mq135": "102.4 → Normal VOC level",
    "mq3": "14.8 → Low ethanol emission",
    "temperature": "24.1°C → Within ideal range",
    "humidity": "59% → Optimal for storage",
    "freshness": "FRESH",
    "shelf_life": "10-12 days (under proper storage)"
  },
  "model_probabilities": {
    "fresh": 0.92,
    "partial": 0.06,
    "spoiled": 0.02
  }
}
```

### 4. Frontend Display

```javascript
// Extract data from response
const { sensor_readings, descriptions, final_category, shelf_life_days } = analysisData;

// Display in Output component:
// - Show uploaded image
// - Display sensor readings with descriptions
// - Show freshness status with color coding
// - Display shelf life estimate
// - Show model confidence (if available)
```

## Sensor Scoring System

### MQ135 (Air Quality Sensor)
- **Fresh:** 80-120 ppm (low VOC)
- **Partial:** 150-220 ppm (moderate VOC)
- **Spoiled:** 250-400 ppm (high VOC, decay gases)

### MQ3 (Alcohol Sensor)
- **Fresh:** 5-20 ppm (minimal ethanol)
- **Partial:** 25-45 ppm (fermentation starting)
- **Spoiled:** 60-120 ppm (active fermentation)

### Temperature
- **Fresh:** 18-26°C (cool storage)
- **Partial:** 24-28°C (room temp)
- **Spoiled:** 25-30°C (warm, accelerated decay)

### Humidity
- **Fresh:** 50-65% (optimal)
- **Partial:** 55-70% (acceptable)
- **Spoiled:** 70-85% (high moisture)

## Classification Logic

```python
def classify_freshness(mq135, mq3, temp, humidity):
    scores = {"fresh": 0, "partial": 0, "spoiled": 0}
    
    # Score each sensor
    for sensor_value, thresholds in sensors:
        if in_fresh_range(sensor_value, thresholds):
            scores["fresh"] += 1
        elif in_partial_range(sensor_value, thresholds):
            scores["partial"] += 1
        else:
            scores["spoiled"] += 1
    
    # Winner: highest score (with freshness preference on tie)
    return max(scores, key=lambda k: (scores[k], freshness_priority[k]))
```

## Fusion Strategy

```python
def fuse_model_with_sensors(model_pred, sensor_pred, ...):
    # Priority: Sensors override if indicating worse condition
    
    if sensor_category_worse_than_model:
        return sensor_category  # Safety override
    else:
        return model_category   # Trust ML model
    
    # Adjust shelf life based on final decision
```

## Error Handling

1. **No model available:** Falls back to sensor-only classification
2. **Invalid image:** Returns 500 error with message
3. **Unknown fruit:** Uses default apple thresholds
4. **Missing sensors:** Generates realistic synthetic values
5. **Backend down:** Frontend shows connection error

## Performance Considerations

- **Image preprocessing:** OpenCV (fast, ~100ms)
- **ML inference:** TensorFlow (~200-500ms)
- **Sensor scoring:** NumPy/Python (< 10ms)
- **Total response time:** ~500-1000ms

## Security Notes

- Temporary files cleaned up after processing
- CORS restricted to localhost (dev mode)
- No authentication (add for production)
- File size limits recommended (not implemented)

---

**This architecture enables fast, accurate fruit freshness detection combining computer vision and sensor data!** 🎯
