import React from 'react';
import { useLocation } from 'react-router-dom';

const Output = () => {
    const location = useLocation();
    const uploadedImage = location.state?.imageUrl;
    const analysisData = location.state?.analysisData;

    // Extract data from analysis or use defaults
    const sensorReadings = analysisData?.sensor_readings || {
        mq135: 102.4,
        mq3: 14.8,
        temperature: 24.1,
        humidity: 59
    };

    const descriptions = analysisData?.descriptions || {
        mq135: "102.4 → Normal VOC level",
        mq3: "14.8 → Low ethanol emission",
        temperature: "24.1°C → Within ideal range",
        humidity: "59% → Optimal for storage",
        freshness: "FRESH",
        shelf_life: "10-12 days (under proper storage)"
    };

    const finalCategory = analysisData?.final_category?.toUpperCase() || "FRESH";
    const fruitName = analysisData?.fruit ? analysisData.fruit.charAt(0).toUpperCase() + analysisData.fruit.slice(1) : "Fruit";
    const shelfLifeDays = analysisData?.shelf_life_days || 10;

    return (
        <section className="output-page">
            <div className="output-container">
                {/* Top Blue Card - Image + Metrics Side by Side */}
                <div className="output-top-card">
                    <div className="output-image-wrapper">
                        {uploadedImage ? (
                            <img
                                src={uploadedImage}
                                alt="Uploaded Food"
                                className="output-food-image"
                            />
                        ) : (
                            <div className="output-food-image" style={{ backgroundColor: '#ddd', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                                <span>No Image</span>
                            </div>
                        )}
                    </div>
                    <div className="output-metrics-text">
                        <h3 className="metrics-header-title">Analysis Results for {fruitName}</h3>
                        <p>MQ135: {descriptions.mq135}</p>
                        <p>MQ3: {descriptions.mq3}</p>
                        <p>Temperature: {descriptions.temperature}</p>
                        <p>Humidity: {descriptions.humidity}</p>
                        <p>Final Freshness: <strong>{finalCategory}</strong></p>
                        <p>Remaining Shelf Life: {descriptions.shelf_life}</p>
                        {analysisData?.reason && (
                            <p style={{ fontSize: '0.9em', marginTop: '10px', color: '#666' }}>
                                Note: {analysisData.reason}
                            </p>
                        )}
                    </div>
                </div>

                {/* Bottom Section - Sensors + Summary */}
                <div className="output-bottom-section">
                    {/* Left: Sensor Cards */}
                    <div className="output-left-sensors">
                        {/* MQ135 Sensor */}
                        <div className="sensor-box mq135-box">
                            <div className="sensor-label-small">MQ135 SENSOR</div>
                            <div className="sensor-value-big">{sensorReadings.mq135}</div>
                            <div className="sensor-desc-small">{descriptions.mq135.split('→')[1]?.trim() || "VOC level"}</div>
                        </div>

                        {/* MQ3 Sensor */}
                        <div className="sensor-box mq3-box">
                            <div className="sensor-label-small">MQ3 SENSOR</div>
                            <div className="sensor-value-big">{sensorReadings.mq3}</div>
                            <div className="sensor-desc-small">{descriptions.mq3.split('→')[1]?.trim() || "Ethanol level"}</div>
                        </div>

                        {/* Final Freshness */}
                        <div className="sensor-box freshness-box">
                            <div className="sensor-label-small">FINAL FRESHNESS</div>
                            <div className={`freshness-value ${finalCategory.toLowerCase()}`}>{finalCategory}</div>
                        </div>
                    </div>

                    {/* Right: Temperature, Humidity, Summary */}
                    <div className="output-right-section">
                        <div className="temp-humidity-row">
                            {/* Temperature */}
                            <div className="sensor-box temp-box">
                                <div className="sensor-label-small">TEMPERATURE</div>
                                <div className="sensor-value-big">{sensorReadings.temperature}°C</div>
                            </div>

                            {/* Humidity */}
                            <div className="sensor-box humidity-box">
                                <div className="sensor-label-small">HUMIDITY</div>
                                <div className="sensor-value-big">{sensorReadings.humidity}%</div>
                            </div>
                        </div>

                        {/* Summary Box */}
                        <div className="summary-white-box">
                            <h3>Output Summary of the {fruitName}</h3>
                            <p className="summary-sub">Complete freshness analysis report</p>
                            <div className="summary-list">
                                <p>MQ135: {descriptions.mq135}</p>
                                <p>MQ3: {descriptions.mq3}</p>
                                <p>Temperature: {descriptions.temperature}</p>
                                <p>Humidity: {descriptions.humidity}</p>
                                <p>Final Freshness: <strong>{finalCategory}</strong></p>
                                <p>Remaining Shelf Life: {descriptions.shelf_life}</p>
                                {analysisData?.model_category && (
                                    <p style={{ marginTop: '10px', paddingTop: '10px', borderTop: '1px solid #eee' }}>
                                        Model Prediction: {analysisData.model_category.toUpperCase()} 
                                        {analysisData.confidence && ` (${(analysisData.confidence * 100).toFixed(1)}% confidence)`}
                                    </p>
                                )}
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    );
};

export default Output;
