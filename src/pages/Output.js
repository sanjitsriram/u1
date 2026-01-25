import React, { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";

// 🔥 Firebase SDK
import { initializeApp, getApps, getApp } from "firebase/app";
import { getDatabase, ref, onValue } from "firebase/database";

/* ================= FIREBASE CONFIG ================= */
const firebaseConfig = {
  apiKey: "AIzaSyBGEtwitmlL2-kniav6m8PFeRmvlng9Sv0",
  authDomain: "azalto-2cb3b.firebaseapp.com",
  databaseURL: "https://azalto-2cb3b-default-rtdb.firebaseio.com",
  projectId: "azalto-2cb3b",
  storageBucket: "azalto-2cb3b.firebasestorage.app",
  messagingSenderId: "703455724585",
  appId: "1:703455724585:web:32d8c143cfc2b5f4c20838"
};

// ✅ Safe Firebase init (prevents duplicate app error)
const app = getApps().length ? getApp() : initializeApp(firebaseConfig);
const db = getDatabase(app);
/* ================================================== */

const Output = () => {
  const location = useLocation();
  const uploadedImage = location.state?.imageUrl;
  const analysisData = location.state?.analysisData;

  /* ========= LIVE SENSOR DATA FROM FIREBASE ========= */
  const [sensorReadings, setSensorReadings] = useState({
    mq135: "--",
    mq3: "--",
    temperature: "--",
    humidity: "--"
  });

  useEffect(() => {
    const sensorRef = ref(db, "sensorData");

    const unsubscribe = onValue(sensorRef, (snapshot) => {
      const data = snapshot.val();
      if (!data) return;

      setSensorReadings({
        mq135: data.mq135_ppm,
        mq3: data.mq3_ppm,
        temperature: data.temperature,
        humidity: data.humidity
      });
    });

    return () => unsubscribe();
  }, []);
  /* ================================================= */

  /* ========= UI / DERIVED DATA ========= */
  const finalCategory =
    analysisData?.final_category?.toUpperCase() || "FRESH";

  const fruitName =
    analysisData?.fruit
      ? analysisData.fruit.charAt(0).toUpperCase() +
        analysisData.fruit.slice(1)
      : "Fruit";

  const descriptions = {
    mq135: `${sensorReadings.mq135} → VOC level`,
    mq3: `${sensorReadings.mq3} → Ethanol level`,
    temperature: `${sensorReadings.temperature}°C → Storage temperature`,
    humidity: `${sensorReadings.humidity}% → Storage humidity`,
    shelf_life: analysisData?.shelf_life || "10–12 days (ideal storage)"
  };
  /* ==================================== */

  return (
    <section className="output-page">
      <div className="output-container">

        {/* -------- TOP CARD -------- */}
        <div className="output-top-card">
          <div className="output-image-wrapper">
            {uploadedImage ? (
              <img
                src={uploadedImage}
                alt="Uploaded Food"
                className="output-food-image"
              />
            ) : (
              <div
                className="output-food-image"
                style={{
                  backgroundColor: "#ddd",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center"
                }}
              >
                <span>No Image</span>
              </div>
            )}
          </div>

          <div className="output-metrics-text">
            <h3>Analysis Results for {fruitName}</h3>
            <p>MQ135: {descriptions.mq135}</p>
            <p>MQ3: {descriptions.mq3}</p>
            <p>Temperature: {descriptions.temperature}</p>
            <p>Humidity: {descriptions.humidity}</p>
            <p>
              Final Freshness: <strong>{finalCategory}</strong>
            </p>
            <p>Remaining Shelf Life: {descriptions.shelf_life}</p>
          </div>
        </div>

        {/* -------- BOTTOM SECTION -------- */}
        <div className="output-bottom-section">

          {/* LEFT SENSOR CARDS */}
          <div className="output-left-sensors">

            <div className="sensor-box mq135-box">
              <div className="sensor-label-small">MQ135 SENSOR</div>
              <div className="sensor-value-big">{sensorReadings.mq135}</div>
              <div className="sensor-desc-small">VOC concentration</div>
            </div>

            <div className="sensor-box mq3-box">
              <div className="sensor-label-small">MQ3 SENSOR</div>
              <div className="sensor-value-big">{sensorReadings.mq3}</div>
              <div className="sensor-desc-small">Ethanol level</div>
            </div>

            <div className="sensor-box freshness-box">
              <div className="sensor-label-small">FINAL FRESHNESS</div>
              <div className={`freshness-value ${finalCategory.toLowerCase()}`}>
                {finalCategory}
              </div>
            </div>

          </div>

          {/* RIGHT SIDE */}
          <div className="output-right-section">

            <div className="temp-humidity-row">
              <div className="sensor-box temp-box">
                <div className="sensor-label-small">TEMPERATURE</div>
                <div className="sensor-value-big">
                  {sensorReadings.temperature}°C
                </div>
              </div>

              <div className="sensor-box humidity-box">
                <div className="sensor-label-small">HUMIDITY</div>
                <div className="sensor-value-big">
                  {sensorReadings.humidity}%
                </div>
              </div>
            </div>

            <div className="summary-white-box">
              <h3>Output Summary of the {fruitName}</h3>
              <p className="summary-sub">Live freshness analysis report</p>
              <div className="summary-list">
                <p>MQ135: {descriptions.mq135}</p>
                <p>MQ3: {descriptions.mq3}</p>
                <p>Temperature: {descriptions.temperature}</p>
                <p>Humidity: {descriptions.humidity}</p>
                <p>
                  Final Freshness: <strong>{finalCategory}</strong>
                </p>
                <p>Remaining Shelf Life: {descriptions.shelf_life}</p>
              </div>
            </div>

          </div>
        </div>

      </div>
    </section>
  );
};

export default Output;
