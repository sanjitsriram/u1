"""
IntelliFresh — Full single-file script (UPDATED)
Fix: corrected use of 'global' inside main(); cleaned and ready-to-run.

Features:
- THRESHOLDS for 25 fruits (MQ135, MQ3, temp, humidity bands)
- Synthetic CSV generation from images (if CSV missing)
- Optional training pipeline (multi-branch CNN + sensors -> class + shelf-life)
- Simple inference function: displays image (in notebook) and prints only sensor readings,
  temperature & humidity, and category label (fresh/partial/spoiled). If model exists, uses model+fusion.
Usage:
- Edit CONFIG paths below
- Run as module:
    python intellifresh_full.py --mode infer --image "/path/to/img.jpg" --fruit apple --mq135 120 --mq3 30 --temp 25 --hum 60
- Or run training:
    python intellifresh_full.py --mode train
"""

import os
import sys
import json
import random
import argparse
import joblib
import numpy as np
import pandas as pd
import cv2
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers
from tensorflow.keras.applications import MobileNetV2
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from tensorflow.keras.utils import to_categorical

# Notebook display helpers (used only if running inside a notebook)
try:
    from IPython.display import display, Image as IPyImage
    IN_NOTEBOOK = True
except Exception:
    IN_NOTEBOOK = False

# ---------------------------
# CONFIG - Edit these paths
# ---------------------------
IMG_SIZE = (160, 160)
BATCH_SIZE = 16
EPOCHS = 12
RANDOM_SEED = 42

IMG_DIR = "data/images"               # directory of images
CSV_PATH = "data/labels_sensors.csv"  # optional CSV linking images to labels + sensors
GENERATE_SYNTHETIC_CSV_IF_MISSING = True

MODEL_PATH = "intellifresh_multibranch.h5"
LABEL_ENCODER_PATH = "label_encoder.joblib"
SENSOR_SCALER_PATH = "sensor_scaler.joblib"
THRESHOLDS_JSON = "intellifresh_thresholds.json"

# Make reproducible
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)
tf.random.set_seed(RANDOM_SEED)

# ---------------------------
# 25-fruit Thresholds
# ---------------------------
THRESHOLDS = {
    "apple":      {"mq135":(80,120,150,220,250,400), "mq3":(5,20,25,45,60,120),  "temp":(20,26,24,28,25,30), "hum":(50,65,55,70,70,85)},
    "banana":     {"mq135":(70,110,140,200,230,350), "mq3":(5,18,25,40,50,110),  "temp":(20,27,24,30,26,32), "hum":(55,70,65,80,75,90)},
    "tomato":     {"mq135":(60,100,130,180,200,320), "mq3":(4,15,18,30,35,90),   "temp":(18,24,22,26,24,30), "hum":(55,70,60,75,70,85)},
    "orange":     {"mq135":(70,115,130,180,200,300), "mq3":(3,12,15,28,35,90),   "temp":(18,25,22,27,24,29), "hum":(50,65,55,70,65,85)},
    "grapes":     {"mq135":(60,95,120,170,200,340),  "mq3":(5,13,15,30,40,100),  "temp":(18,24,20,26,22,29), "hum":(45,60,55,70,65,85)},
    "pear":       {"mq135":(70,110,130,180,210,360), "mq3":(6,15,15,35,40,105),  "temp":(18,25,20,27,24,30), "hum":(50,65,55,70,65,85)},
    "strawberry": {"mq135":(55,95,110,170,200,300),  "mq3":(3,10,12,25,30,90),   "temp":(16,22,18,25,20,28), "hum":(50,65,60,75,70,90)},
    "mango":      {"mq135":(80,130,160,230,260,380), "mq3":(8,22,30,55,60,140),  "temp":(22,28,24,30,26,32), "hum":(55,75,60,80,70,90)},
    "papaya":     {"mq135":(75,125,150,210,240,360), "mq3":(6,20,25,45,50,120),  "temp":(22,28,24,30,26,33), "hum":(55,75,60,80,70,90)},
    "pineapple":  {"mq135":(70,120,140,200,230,360), "mq3":(5,18,20,40,40,110),  "temp":(18,26,20,28,22,30), "hum":(55,70,60,75,70,85)},
    "avocado":    {"mq135":(75,120,150,210,230,380), "mq3":(6,20,20,40,45,120),  "temp":(18,25,20,27,22,30), "hum":(55,70,60,75,70,88)},
    "kiwi":       {"mq135":(65,100,120,180,200,320), "mq3":(4,15,15,30,30,80),   "temp":(16,22,18,24,20,28), "hum":(50,65,55,70,65,85)},
    "watermelon": {"mq135":(60,100,120,170,180,300), "mq3":(2,10,8,20,20,70),    "temp":(18,24,20,26,22,28), "hum":(50,70,60,75,70,85)},
    "cantaloupe": {"mq135":(65,105,130,180,200,320), "mq3":(4,12,12,28,30,80),   "temp":(18,26,20,28,22,30), "hum":(55,70,60,75,70,88)},
    "peach":      {"mq135":(70,110,140,190,220,340), "mq3":(5,18,18,35,35,100),  "temp":(18,25,20,27,22,30), "hum":(50,70,60,75,70,85)},
    "plum":       {"mq135":(65,105,130,185,200,320), "mq3":(4,15,15,30,30,90),   "temp":(17,24,19,26,22,28), "hum":(50,68,58,75,68,85)},
    "pomegranate":{"mq135":(70,115,130,190,200,340), "mq3":(3,12,12,25,25,80),   "temp":(18,25,20,27,22,30), "hum":(45,65,55,72,65,85)},
    "cherry":     {"mq135":(60,100,120,170,180,300), "mq3":(3,10,10,22,20,70),   "temp":(16,22,18,24,20,28), "hum":(50,65,55,70,70,85)},
    "lemon":      {"mq135":(60,100,110,160,150,260), "mq3":(2,8,6,15,10,40),     "temp":(16,22,18,24,20,28), "hum":(45,65,50,70,60,80)},
    "lime":       {"mq135":(60,100,110,160,150,260), "mq3":(2,8,6,15,10,40),     "temp":(16,22,18,24,20,28), "hum":(45,65,50,70,60,80)},
    "guava":      {"mq135":(70,115,140,190,200,360), "mq3":(6,20,20,40,40,110),  "temp":(20,27,22,30,24,32), "hum":(55,75,60,80,70,90)},
    "coconut":    {"mq135":(60,100,90,140,150,260),  "mq3":(2,8,5,12,10,40),    "temp":(18,26,20,28,22,30), "hum":(55,70,60,78,70,88)},
    "lychee":     {"mq135":(65,105,120,170,190,320), "mq3":(4,12,10,25,20,80),   "temp":(18,24,20,26,22,30), "hum":(60,75,65,80,70,90)},
    "apricot":    {"mq135":(65,105,125,175,180,300), "mq3":(4,12,12,28,25,80),   "temp":(16,24,18,26,20,28), "hum":(50,70,60,75,70,85)},
    "fig":        {"mq135":(70,120,140,200,220,360), "mq3":(6,20,20,45,40,120),  "temp":(20,28,22,30,24,32), "hum":(55,75,60,82,70,90)}
}

# Save thresholds JSON for reuse (overwrites existing)
try:
    with open(THRESHOLDS_JSON, "w") as fh:
        json.dump(THRESHOLDS, fh, indent=2)
except Exception:
    pass

# ---------------------------
# Utilities: sampling, mapping, fusion
# ---------------------------
def _rand_in_band(low, high):
    return round(random.uniform(low, high), 2)

def sample_sensor_values(fruit_name, label):
    fn = fruit_name.lower()
    if fn not in THRESHOLDS:
        raise KeyError(f"Fruit '{fruit_name}' not in THRESHOLDS.")
    info = THRESHOLDS[fn]
    def pick(band): return _rand_in_band(band[0], band[1])
    if label == "fresh":
        mq135 = pick(info["mq135"][:2])
        mq3   = pick(info["mq3"][:2])
        temp  = pick(info["temp"][:2])
        hum   = pick(info["hum"][:2])
    elif label in ("partial","partially","partially fresh"):
        mq135 = pick(info["mq135"][2:4])
        mq3   = pick(info["mq3"][2:4])
        temp  = pick(info["temp"][2:4])
        hum   = pick(info["hum"][2:4])
    else:
        mq135 = pick(info["mq135"][4:6])
        mq3   = pick(info["mq3"][4:6])
        temp  = pick(info["temp"][4:6])
        hum   = pick(info["hum"][4:6])
    return mq135, mq3, temp, hum

def sensor_to_category(fruit_name, mq135, mq3, temp, hum):
    fn = fruit_name.lower()
    if fn not in THRESHOLDS:
        # coarse fallback
        if mq135 < 120 and mq3 < 20:
            return "fresh", {"fresh":2}
        if mq135 < 220 and mq3 < 50:
            return "partial", {"partial":1}
        return "spoiled", {"spoiled":2}
    info = THRESHOLDS[fn]
    scores = {"fresh":0,"partial":0,"spoiled":0}
    mq135_b = info["mq135"]
    if mq135_b[0] <= mq135 <= mq135_b[1]: scores["fresh"] += 1
    elif mq135_b[2] <= mq135 <= mq135_b[3]: scores["partial"] += 1
    elif mq135 >= mq135_b[4]: scores["spoiled"] += 1
    mq3_b = info["mq3"]
    if mq3_b[0] <= mq3 <= mq3_b[1]: scores["fresh"] += 1
    elif mq3_b[2] <= mq3 <= mq3_b[3]: scores["partial"] += 1
    elif mq3 >= mq3_b[4]: scores["spoiled"] += 1
    t_b = info["temp"]
    if t_b[0] <= temp <= t_b[1]: scores["fresh"] += 1
    elif t_b[2] <= temp <= t_b[3]: scores["partial"] += 1
    elif temp >= t_b[4]: scores["spoiled"] += 1
    h_b = info["hum"]
    if h_b[0] <= hum <= h_b[1]: scores["fresh"] += 1
    elif h_b[2] <= hum <= h_b[3]: scores["partial"] += 1
    elif hum >= h_b[4]: scores["spoiled"] += 1
    order_pref = {"fresh":2,"partial":1,"spoiled":0}
    winner = max(scores, key=lambda k: (scores[k], order_pref[k]))
    return winner, scores

def fuse_model_with_sensors(pred_label, pred_probs, shelf_days, fruit, mq135, mq3, temp, hum):
    sensor_cat, sensor_scores = sensor_to_category(fruit, mq135, mq3, temp, hum)
    adjusted = {"adjusted_label": pred_label, "adjusted_probs": list(pred_probs), "adjusted_shelf_days": shelf_days, "reason": ""}
    order = {"fresh":0, "partial":1, "spoiled":2}
    try:
        model_idx = {"fresh":0,"partial":1,"spoiled":2}[pred_label]
    except Exception:
        model_idx = int(np.argmax(pred_probs))
        pred_label = ["fresh","partial","spoiled"][model_idx]
    if order[sensor_cat] > model_idx:
        adjusted["adjusted_label"] = sensor_cat
        new_probs = [0.05,0.05,0.05]
        new_probs[order[sensor_cat]] = 0.9
        adjusted["adjusted_probs"] = new_probs
        if sensor_cat == "spoiled":
            adjusted["adjusted_shelf_days"] = min(shelf_days, 0.5)
        elif sensor_cat == "partial":
            adjusted["adjusted_shelf_days"] = max(0.5, shelf_days * 0.5)
        adjusted["reason"] = f"Sensor override (sensor_cat={sensor_cat}, sensor_scores={sensor_scores})"
    else:
        adjusted["reason"] = f"No override (sensor_cat={sensor_cat}, sensor_scores={sensor_scores})"
    return adjusted

# ---------------------------
# Data ingestion / synthetic CSV creation
# ---------------------------
def ensure_csv_and_paths(img_dir=IMG_DIR, csv_path=CSV_PATH, generate_if_missing=GENERATE_SYNTHETIC_CSV_IF_MISSING):
    if not os.path.isdir(img_dir):
        raise FileNotFoundError(f"Image directory not found: {img_dir}")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        required_simple = {'filename','fruit','label'}
        if not required_simple.issubset(set(df.columns)):
            raise ValueError(f"CSV found but missing required columns: {required_simple}. Found: {list(df.columns)}")
        df['filename'] = df['filename'].astype(str)
        df['filepath'] = df['filename'].apply(lambda x: os.path.join(img_dir, x))
        df = df[df['filepath'].apply(os.path.exists)].reset_index(drop=True)
        if not all(c in df.columns for c in ['mq135','mq3','temperature','humidity']):
            if generate_if_missing:
                mq135_list, mq3_list, t_list, h_list = [],[],[],[]
                for _, r in df.iterrows():
                    mq135,mq3,temp,hum = sample_sensor_values(r['fruit'], r['label'])
                    mq135_list.append(mq135); mq3_list.append(mq3); t_list.append(temp); h_list.append(hum)
                df['mq135'] = mq135_list
                df['mq3'] = mq3_list
                df['temperature'] = t_list
                df['humidity'] = h_list
            else:
                raise ValueError("CSV missing sensor columns and generation disabled.")
        if 'shelf_life_days' not in df.columns:
            def default_shelf(lbl):
                if lbl.lower().startswith('fresh'): return 10.0
                if lbl.lower().startswith('partial'): return 4.0
                return 1.0
            df['shelf_life_days'] = df['label'].apply(default_shelf)
        df['label'] = df['label'].astype(str).str.strip().str.lower().replace({'partially fresh':'partial','partially_fresh':'partial'})
        return df
    else:
        if not generate_if_missing:
            raise FileNotFoundError(f"No CSV at {csv_path} and generation disabled.")
        image_files = [f for f in os.listdir(img_dir) if os.path.isfile(os.path.join(img_dir,f))]
        if not image_files:
            raise FileNotFoundError(f"No images found in {img_dir} to generate CSV.")
        rows = []
        for fn in image_files:
            fname_lower = fn.lower()
            fruit_found = None
            for fruit in THRESHOLDS.keys():
                if fruit in fname_lower:
                    fruit_found = fruit
                    break
            if fruit_found is None:
                fruit_found = 'apple'
            label = random.choices(['fresh','partial','spoiled'], weights=[0.6,0.25,0.15])[0]
            mq135,mq3,temp,hum = sample_sensor_values(fruit_found, label)
            shelf = 10.0 if label=='fresh' else (4.0 if label=='partial' else 1.0)
            rows.append({
                "filename": fn,
                "fruit": fruit_found,
                "label": label,
                "shelf_life_days": shelf,
                "mq135": mq135,
                "mq3": mq3,
                "temperature": temp,
                "humidity": hum
            })
        df = pd.DataFrame(rows)
        os.makedirs(os.path.dirname(csv_path), exist_ok=True)
        df.to_csv(csv_path, index=False)
        df['filepath'] = df['filename'].apply(lambda x: os.path.join(img_dir,x))
        return df

# ---------------------------
# Image preprocessing & tf.data
# ---------------------------
def load_and_preprocess_image(path, img_size=IMG_SIZE):
    img = cv2.imread(path)
    if img is None:
        raise ValueError(f"Cannot read image {path}")
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img = cv2.resize(img, img_size)
    img = img.astype("float32") / 255.0
    return img

def build_tf_dataset_from_df(df, sensor_scaler=None, label_encoder=None, batch_size=BATCH_SIZE, shuffle=True):
    filepaths = df['filepath'].values
    sensors = df[['mq135','mq3','temperature','humidity']].values.astype(float)
    if sensor_scaler is None:
        sensor_scaler = StandardScaler().fit(sensors)
    sensors_scaled = sensor_scaler.transform(sensors)
    if label_encoder is None:
        le = LabelEncoder()
        df['label_idx'] = le.fit_transform(df['label'])
        label_encoder = le
    else:
        df['label_idx'] = label_encoder.transform(df['label'])
    num_classes = len(label_encoder.classes_)
    classes = to_categorical(df['label_idx'], num_classes=num_classes)
    shelf = df['shelf_life_days'].astype(float).values

    def gen():
        for p,s,c,sh in zip(filepaths, sensors_scaled, classes, shelf):
            img = load_and_preprocess_image(p)
            yield {"image": img, "sensors": s}, {"class_out": c, "shelf_out": sh}

    output_types = ({"image": tf.float32, "sensors": tf.float32}, {"class_out": tf.float32, "shelf_out": tf.float32})
    output_shapes = ({"image": tf.TensorShape([IMG_SIZE[0], IMG_SIZE[1], 3]), "sensors": tf.TensorShape([4])},
                     {"class_out": tf.TensorShape([num_classes]), "shelf_out": tf.TensorShape([])})
    ds = tf.data.Dataset.from_generator(gen, output_types=output_types, output_shapes=output_shapes)
    if shuffle:
        ds = ds.shuffle(buffer_size=len(df))
    ds = ds.batch(batch_size).prefetch(tf.data.AUTOTUNE)
    return ds, sensor_scaler, label_encoder

# ---------------------------
# Model definition
# ---------------------------
def build_intellifresh_model(img_size=IMG_SIZE, sensor_dim=4, num_classes=3):
    base_cnn = MobileNetV2(input_shape=(img_size[0], img_size[1], 3), include_top=False, weights="imagenet")
    base_cnn.trainable = False
    img_input = layers.Input(shape=(img_size[0], img_size[1], 3), name="image")
    x = tf.keras.applications.mobilenet_v2.preprocess_input(img_input)
    x = base_cnn(x, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.BatchNormalization()(x)
    x = layers.Dense(256, activation="relu")(x)
    x = layers.Dropout(0.3)(x)
    img_features = layers.Dense(128, activation="relu")(x)

    sensor_input = layers.Input(shape=(sensor_dim,), name="sensors")
    s = layers.BatchNormalization()(sensor_input)
    s = layers.Dense(64, activation="relu")(s)
    s = layers.Dropout(0.2)(s)
    s = layers.Dense(32, activation="relu")(s)
    sensor_features = layers.Dense(16, activation="relu")(s)

    combined = layers.concatenate([img_features, sensor_features], axis=-1)
    f = layers.Dense(128, activation="relu")(combined)
    f = layers.Dropout(0.3)(f)
    f = layers.Dense(64, activation="relu")(f)

    class_out = layers.Dense(num_classes, activation="softmax", name="class_out")(f)
    shelf_out = layers.Dense(1, activation="linear", name="shelf_out")(f)

    model = models.Model(inputs=[img_input, sensor_input], outputs=[class_out, shelf_out], name="IntelliFreshNet")
    return model

# ---------------------------
# Full training pipeline
# ---------------------------
def run_training_pipeline():
    df = ensure_csv_and_paths(IMG_DIR, CSV_PATH, GENERATE_SYNTHETIC_CSV_IF_MISSING)
    df = df.sample(frac=1.0, random_state=RANDOM_SEED).reset_index(drop=True)
    train_idx, val_idx = train_test_split(np.arange(len(df)), test_size=0.15, random_state=RANDOM_SEED, stratify=df['label'])
    df_train = df.iloc[train_idx].reset_index(drop=True)
    df_val = df.iloc[val_idx].reset_index(drop=True)
    train_ds, sensor_scaler, label_encoder = build_tf_dataset_from_df(df_train, sensor_scaler=None, label_encoder=None, batch_size=BATCH_SIZE, shuffle=True)
    val_ds, _, _ = build_tf_dataset_from_df(df_val, sensor_scaler=sensor_scaler, label_encoder=label_encoder, batch_size=BATCH_SIZE, shuffle=False)
    num_classes = len(label_encoder.classes_)
    model = build_intellifresh_model(img_size=IMG_SIZE, sensor_dim=4, num_classes=num_classes)
    model.compile(optimizer=optimizers.Adam(learning_rate=1e-4),
                  loss={"class_out":"categorical_crossentropy","shelf_out":"mse"},
                  loss_weights={"class_out":1.0,"shelf_out":0.5},
                  metrics={"class_out":"accuracy","shelf_out":tf.keras.metrics.RootMeanSquaredError()})
    model.summary()
    history = model.fit(train_ds, validation_data=val_ds, epochs=EPOCHS)
    model.save(MODEL_PATH)
    joblib.dump(label_encoder, LABEL_ENCODER_PATH)
    joblib.dump(sensor_scaler, SENSOR_SCALER_PATH)
    with open(THRESHOLDS_JSON, "w") as f:
        json.dump(THRESHOLDS, f, indent=2)
    print("Training complete. Saved artifacts.")
    return model, label_encoder, sensor_scaler, history

# ---------------------------
# Inference & simple output (ONLY prints sensor readings + image + category)
# ---------------------------
def load_artifacts_if_available():
    model_avail = False
    model = None; le = None; scaler = None
    if os.path.exists(MODEL_PATH) and os.path.exists(LABEL_ENCODER_PATH) and os.path.exists(SENSOR_SCALER_PATH):
        try:
            model = tf.keras.models.load_model(MODEL_PATH)
            le = joblib.load(LABEL_ENCODER_PATH)
            scaler = joblib.load(SENSOR_SCALER_PATH)
            model_avail = True
        except Exception as e:
            print("Warning: failed to load artifacts:", e)
            model_avail = False
    return model_avail, model, le, scaler

def simple_inference(image_path, fruit_name, mq135, mq3, temperature, humidity):
    # Display image if in notebook
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    if IN_NOTEBOOK:
        try:
            display(IPyImage(filename=image_path))
        except Exception:
            pass
    # sensor-only
    sensor_cat, sensor_scores = sensor_to_category(fruit_name, mq135, mq3, temperature, humidity)
    model_avail, model, le, scaler = load_artifacts_if_available()
    result = {
        "image_path": image_path,
        "mq135": mq135, "mq3": mq3, "temperature": temperature, "humidity": humidity,
        "sensor_category": sensor_cat, "sensor_scores": sensor_scores,
        "model_category": None, "final_category": None, "reason": ""
    }
    if model_avail:
        img = load_and_preprocess_image(image_path, IMG_SIZE)
        img = np.expand_dims(img, axis=0)
        sensor_vec = np.array([[mq135, mq3, temperature, humidity]], dtype=float)
        try:
            sensor_scaled = scaler.transform(sensor_vec)
        except Exception:
            sensor_scaled = sensor_vec
        class_prob, shelf_pred = model.predict({"image": img, "sensors": sensor_scaled}, verbose=0)
        class_idx = int(np.argmax(class_prob[0]))
        try:
            model_label = le.inverse_transform([class_idx])[0]
        except Exception:
            idx_to_label = ["fresh","partial","spoiled"]
            model_label = idx_to_label[class_idx]
        result["model_category"] = model_label
        adjusted = fuse_model_with_sensors(model_label, class_prob[0], float(shelf_pred[0][0]),
                                          fruit_name, mq135, mq3, temperature, humidity)
        result["final_category"] = adjusted["adjusted_label"]
        result["reason"] = adjusted["reason"]
    else:
        result["final_category"] = sensor_cat
        result["reason"] = "Model artifacts unavailable; sensor-only decision used."
    # Print concise minimal output
    print("=== IntelliFresh Output ===")
    print("Image:", result["image_path"])
    print(f"MQ135: {result['mq135']}\tMQ3: {result['mq3']}")
    print(f"Temp: {result['temperature']} °C\tHumidity: {result['humidity']} %")
    if result["model_category"] is not None:
        print("Model label:", result["model_category"])
    print("Sensor label:", result["sensor_category"])
    print("Final label:", result["final_category"])
    print("Note:", result["reason"])
    print("===========================")
    return result

# ---------------------------
# CLI entrypoint (fixed global usage)
# ---------------------------
def main():
    global IMG_DIR, CSV_PATH  # declare globals at function start before assignment

    parser = argparse.ArgumentParser(description="IntelliFresh full script")
    parser.add_argument("--mode", choices=["train","infer"], default="infer", help="train or infer")
    parser.add_argument("--image", type=str, help="Path to image for inference")
    parser.add_argument("--fruit", type=str, help="Fruit name for sensor thresholds (e.g., apple)")
    parser.add_argument("--mq135", type=float, help="MQ135 reading (numeric)")
    parser.add_argument("--mq3", type=float, help="MQ3 reading (numeric)")
    parser.add_argument("--temp", type=float, help="Temperature (C)")
    parser.add_argument("--hum", type=float, help="Humidity (%)")
    parser.add_argument("--img_dir", type=str, default=IMG_DIR, help="Images dir")
    parser.add_argument("--csv", type=str, default=CSV_PATH, help="CSV path")
    args, _ = parser.parse_known_args()

    # TRAIN MODE
    if args.mode == "train":
        print("Running training pipeline...")
        IMG_DIR = args.img_dir       # safe because declared global above
        CSV_PATH = args.csv
        run_training_pipeline()
        print("Training finished.")
        return

    # INFER MODE
    if args.mode == "infer":
        if not args.image:
            print("ERROR: --image required for inference")
            sys.exit(1)
        if not args.fruit:
            print("ERROR: --fruit required for inference")
            sys.exit(1)

        # Default to synthetic fresh readings if not given
        if args.mq135 is None or args.mq3 is None or args.temp is None or args.hum is None:
            mq135, mq3, temp, hum = sample_sensor_values(args.fruit.lower(), "fresh")
        else:
            mq135 = args.mq135
            mq3 = args.mq3
            temp = args.temp
            hum  = args.hum

        simple_inference(args.image, args.fruit.lower(), mq135, mq3, temp, hum)
        return

if __name__ == "__main__":
    main()
