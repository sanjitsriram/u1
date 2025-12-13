import React from 'react';
import { useNavigate } from 'react-router-dom';

const Hero = () => {
    const navigate = useNavigate();

    return (
        <section className="hero">
            <div className="hero-content">
                <h1 className="hero-title">IntelliFresh</h1>
                <h2 className="hero-subtitle">Smart Food Freshness Detection</h2>
                <p className="hero-description">
                    AI + IoT-powered system to estimate the freshness of
                    <br />
                    fruits and vegetables in real time.
                </p>
                <div className="hero-buttons">
                    <button
                        type="button"
                        className="btn btn-primary"
                        onClick={() => navigate('/scan')}
                    >
                        Start Scan
                    </button>
                    <button type="button" className="btn btn-secondary">View Sensors Used</button>
                </div>
            </div>
        </section>
    );
};

export default Hero;
