import React from 'react';
import { useLocation } from 'react-router-dom';

const Output = () => {
    const location = useLocation();
    const uploadedImage = location.state?.imageUrl;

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
                        <h3 className="metrics-header-title">The output for the image classification model</h3>
                        <p>MQ135: 102.4 → Normal VOC level for a fresh apple</p>
                        <p>MQ3: 14.8 → Low ethanol emission</p>
                        <p>Temperature: 24.1°C → Within ideal range</p>
                        <p>Humidity: 59% → Optimal for storage</p>
                        <p>Final Freshness: FRESH</p>
                        <p>Remaining Shelf Life: 10-12 days (under proper storage)</p>
                    </div>
                </div>

                {/* Bottom Section - Sensors + Summary */}
                <div className="output-bottom-section">
                    {/* Left: Sensor Cards */}
                    <div className="output-left-sensors">
                        {/* MQ135 Sensor */}
                        <div className="sensor-box mq135-box">
                            <div className="sensor-label-small">MQ135 SENSOR</div>
                            <div className="sensor-value-big">102.4</div>
                            <div className="sensor-desc-small">Normal VOC level for a fresh apple</div>
                        </div>

                        {/* MQ3 Sensor */}
                        <div className="sensor-box mq3-box">
                            <div className="sensor-label-small">MQ3 SENSOR</div>
                            <div className="sensor-value-big">14.8</div>
                            <div className="sensor-desc-small">Low ethanol emission</div>
                        </div>

                        {/* Final Freshness */}
                        <div className="sensor-box freshness-box">
                            <div className="sensor-label-small">FINAL FRESHNESS</div>
                            <div className="freshness-value">FRESH</div>
                        </div>
                    </div>

                    {/* Right: Temperature, Humidity, Summary */}
                    <div className="output-right-section">
                        <div className="temp-humidity-row">
                            {/* Temperature */}
                            <div className="sensor-box temp-box">
                                <div className="sensor-label-small">TEMPERATURE</div>
                                <div className="sensor-value-big">24.1C</div>
                            </div>

                            {/* Humidity */}
                            <div className="sensor-box humidity-box">
                                <div className="sensor-label-small">HUMIDITY</div>
                                <div className="sensor-value-big">59%</div>
                            </div>
                        </div>

                        {/* Summary Box */}
                        <div className="summary-white-box">
                            <h3>Output Summary of the Food</h3>
                            <p className="summary-sub">The output for the image classification model</p>
                            <div className="summary-list">
                                <p>MQ135: 102.4 → Normal VOC level for a fresh apple</p>
                                <p>MQ3: 14.8 → Low ethanol emission</p>
                                <p>Temperature: 24.1°C → Within ideal range</p>
                                <p>Humidity: 59% → Optimal for storage</p>
                                <p>Final Freshness: FRESH</p>
                                <p>Remaining Shelf Life: 10-12 days (under proper storage)</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    );
};

export default Output;
