import React from 'react';

const Output = () => {
    return (
        <section className="output-page">
            <div className="output-container">
                <h1 className="output-main-title">Output Summary of the Food</h1>

                <div className="output-content">
                    {/* Left Side - Image Display */}
                    <div className="output-image-section">
                        <div className="output-image-card">
                            <img
                                src="/api/placeholder/300/300"
                                alt="Fresh Apple"
                                className="output-image"
                            />
                            <div className="output-image-info">
                                <p className="output-info-title">The output for the image classification model</p>
                                <div className="output-metrics">
                                    <p><strong>MQ135:</strong> 102.4 → Normal VOC level for a fresh apple</p>
                                    <p><strong>MQ3:</strong> 14.8 → Low ethanol emission</p>
                                    <p><strong>Temperature:</strong> 24.1°C → Within ideal range</p>
                                    <p><strong>Humidity:</strong> 59% → Optimal for storage</p>
                                    <p><strong>Final Freshness:</strong> FRESH</p>
                                    <p><strong>Remaining Shelf Life:</strong> 10-12 days (under proper storage)</p>
                                </div>
                            </div>
                        </div>
                    </div>

                    {/* Right Side - Sensor Data Cards */}
                    <div className="output-sensors-section">
                        <div className="sensor-grid-output">
                            {/* MQ135 Sensor Card */}
                            <div className="sensor-card-output mq135">
                                <h3 className="sensor-label">MQ135 Sensor</h3>
                                <div className="sensor-value">102.4</div>
                                <p className="sensor-desc">Normal VOC level for a fresh apple</p>
                            </div>

                            {/* Temperature Card */}
                            <div className="sensor-card-output temperature">
                                <h3 className="sensor-label">Temperature</h3>
                                <div className="sensor-value">24.1C</div>
                            </div>

                            {/* MQ3 Sensor Card */}
                            <div className="sensor-card-output mq3">
                                <h3 className="sensor-label">MQ3 Sensor</h3>
                                <div className="sensor-value">14.8</div>
                                <p className="sensor-desc">Low ethanol emission</p>
                            </div>

                            {/* Humidity Card */}
                            <div className="sensor-card-output humidity">
                                <h3 className="sensor-label">Humidity</h3>
                                <div className="sensor-value">59%</div>
                            </div>

                            {/* Final Freshness Card - Full Width */}
                            <div className="sensor-card-output freshness">
                                <h3 className="sensor-label">Final Freshness</h3>
                                <div className="sensor-value-large">FRESH</div>
                            </div>
                        </div>

                        {/* Summary Box */}
                        <div className="output-summary-box">
                            <h3>Output Summary of the Food</h3>
                            <p className="summary-subtitle">The output for the image classification model</p>
                            <div className="summary-details">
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
