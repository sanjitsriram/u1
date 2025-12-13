import React from 'react';

const Sensors = () => {
    return (
        <section className="sensors-section">
            <div className="sensors-container">
                <h2 className="section-title">Sensors Used</h2>
                <p className="section-subtitle">High-precision environmental and chemical monitoring</p>

                <div className="sensors-grid">
                    {/* MQ135 Sensor */}
                    <div className="sensor-card">
                        <div className="sensor-icon-wrapper">
                            {/* Custom SVG for Gas Sensor (Mesh Cap Style) */}
                            <svg width="80" height="80" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                                <rect x="20" y="60" width="60" height="20" rx="4" fill="#3B71F3" />
                                <path d="M30 60 V 30 C 30 20 70 20 70 30 V 60" fill="#E3F2FD" stroke="#3B71F3" strokeWidth="3" />
                                {/* Mesh grid */}
                                <line x1="35" y1="35" x2="65" y2="35" stroke="#3B71F3" strokeWidth="1" opacity="0.5" />
                                <line x1="35" y1="45" x2="65" y2="45" stroke="#3B71F3" strokeWidth="1" opacity="0.5" />
                                <line x1="35" y1="55" x2="65" y2="55" stroke="#3B71F3" strokeWidth="1" opacity="0.5" />
                                <line x1="40" y1="30" x2="40" y2="60" stroke="#3B71F3" strokeWidth="1" opacity="0.5" />
                                <line x1="50" y1="30" x2="50" y2="60" stroke="#3B71F3" strokeWidth="1" opacity="0.5" />
                                <line x1="60" y1="30" x2="60" y2="60" stroke="#3B71F3" strokeWidth="1" opacity="0.5" />
                                {/* Pins */}
                                <line x1="35" y1="80" x2="35" y2="90" stroke="#444" strokeWidth="3" />
                                <line x1="45" y1="80" x2="45" y2="90" stroke="#444" strokeWidth="3" />
                                <line x1="55" y1="80" x2="55" y2="90" stroke="#444" strokeWidth="3" />
                                <line x1="65" y1="80" x2="65" y2="90" stroke="#444" strokeWidth="3" />
                            </svg>
                        </div>
                        <h3 className="sensor-name">MQ-135</h3>
                        <div className="sensor-type">Air Quality & VOC Sensor</div>
                        <p className="sensor-description">
                            Detects Volatile Organic Compounds (VOCs), Ammonia (NH3), Nitrogen oxides (NOx), smoke, and CO2.
                            Crucial for detecting early signs of bacterial decomposition and organic decay gases.
                        </p>
                    </div>

                    {/* MQ3 Sensor */}
                    <div className="sensor-card">
                        <div className="sensor-icon-wrapper">
                            {/* Similar Sensor but different accent or inner symbol */}
                            <svg width="80" height="80" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                                <rect x="20" y="60" width="60" height="20" rx="4" fill="#FF9800" />
                                <path d="M30 60 V 30 C 30 20 70 20 70 30 V 60" fill="#FFF3E0" stroke="#FF9800" strokeWidth="3" />
                                {/* Mesh grid */}
                                <circle cx="50" cy="45" r="10" stroke="#FF9800" strokeWidth="2" strokeDasharray="2 2" />
                                {/* Pins */}
                                <line x1="35" y1="80" x2="35" y2="90" stroke="#444" strokeWidth="3" />
                                <line x1="45" y1="80" x2="45" y2="90" stroke="#444" strokeWidth="3" />
                                <line x1="55" y1="80" x2="55" y2="90" stroke="#444" strokeWidth="3" />
                                <line x1="65" y1="80" x2="65" y2="90" stroke="#444" strokeWidth="3" />
                            </svg>
                        </div>
                        <h3 className="sensor-name">MQ-3</h3>
                        <div className="sensor-type">Alcohol / Ethanol Sensor</div>
                        <p className="sensor-description">
                            Highly sensitive to ethanol and alcohol vapors.
                            Specifically monitors fermentation byproducts released during the ripening and spoilage of fruits.
                        </p>
                    </div>

                    {/* DHT Sensor */}
                    <div className="sensor-card">
                        <div className="sensor-icon-wrapper">
                            <svg width="80" height="80" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                                {/* Thermometer */}
                                <path d="M35 30 V 60 C 35 60 30 65 30 70 C 30 78 36 84 44 84 C 52 84 58 78 58 70 C 58 65 53 60 53 60 V 30 C 53 30 53 24 44 24 C 35 24 35 30 35 30 Z" stroke="#00C853" strokeWidth="3" fill="#E8F5E9" />
                                <circle cx="44" cy="70" r="6" fill="#00C853" />
                                {/* Drop */}
                                <path d="M70 35 C 70 35 80 50 80 60 C 80 68 74 74 66 74 C 58 74 52 68 52 60 C 52 50 62 35 62 35" stroke="#2196F3" strokeWidth="3" strokeLinejoin="round" fill="none" />
                            </svg>
                        </div>
                        <h3 className="sensor-name">DHT-22</h3>
                        <div className="sensor-type">Temperature & Humidity</div>
                        <p className="sensor-description">
                            Precise environmental monitoring.
                            Maintains optimal storage conditions and helps predict spoilage rates based on ambient heat and moisture.
                        </p>
                    </div>
                </div>
            </div>
        </section>
    );
};

export default Sensors;
