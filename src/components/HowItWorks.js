import React from 'react';

const HowItWorks = () => {
    const steps = [
        {
            id: 1,
            text: "Collect gas, temperature & humidity data with ESP32"
        },
        {
            id: 2,
            text: "Capture image using phone/web camera"
        },
        {
            id: 3,
            text: "ML model analyzes data & outputs freshness score"
        }
    ];

    return (
        <section id="working" className="section-container">
            <h2 className="section-title">How It Works</h2>
            <div className="steps-container">
                {steps.map((step) => (
                    <div key={step.id} className="step-card">
                        <div className="step-number">{step.id}</div>
                        <p className="step-text">{step.text}</p>
                    </div>
                ))}
            </div>
        </section>
    );
};

export default HowItWorks;
