import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const Scanner = () => {
    const [selectedImage, setSelectedImage] = useState(null);
    const navigate = useNavigate();

    const handleImageChange = (e) => {
        const file = e.target.files[0];
        if (file) {
            setSelectedImage(file);
        }
    };

    const handleOkClick = () => {
        if (selectedImage) {
            // Convert image to data URL and navigate to output page
            const reader = new FileReader();
            reader.onloadend = () => {
                navigate('/output', {
                    state: { imageUrl: reader.result }
                });
            };
            reader.readAsDataURL(selectedImage);
        } else {
            alert('Please upload an image first!');
        }
    };

    return (
        <section id="scan" className="scanner-section">
            <div className="scanner-card">
                <div className="scanner-icon">
                    <svg width="120" height="120" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                        {/* Corners/Viewfinder */}
                        <path d="M20 30 V 20 H 30" stroke="black" strokeWidth="6" strokeLinecap="round" />
                        <path d="M80 30 V 20 H 70" stroke="black" strokeWidth="6" strokeLinecap="round" />
                        <path d="M20 70 V 80 H 30" stroke="black" strokeWidth="6" strokeLinecap="round" />
                        <path d="M80 70 V 80 H 70" stroke="black" strokeWidth="6" strokeLinecap="round" />

                        {/* Plant Icon */}
                        <path d="M50 80 C 50 80 35 75 35 60 C 35 50 45 50 50 55 C 55 50 65 50 65 60 C 65 75 50 80 50 80 Z" stroke="black" strokeWidth="4" strokeLinejoin="round" />
                        <path d="M50 55 V 45" stroke="black" strokeWidth="4" />
                        <path d="M50 45 C 50 45 40 45 40 35 C 40 25 50 25 50 45" stroke="black" strokeWidth="4" />
                        <path d="M50 45 C 50 45 60 45 60 35 C 60 25 50 25 50 45" stroke="black" strokeWidth="4" />
                    </svg>
                </div>
            </div>
            <h2 className="scanner-title">Scanner</h2>

            <div className="scanner-controls">
                <label htmlFor="image-upload" className="upload-label">
                    <input
                        type="file"
                        id="image-upload"
                        accept="image/*"
                        onChange={handleImageChange}
                        className="upload-input"
                    />
                    <span className="upload-button">
                        📁 Upload Image
                    </span>
                </label>

                {selectedImage && (
                    <p className="selected-file-name">{selectedImage.name}</p>
                )}

                <button
                    onClick={handleOkClick}
                    className="btn btn-ok"
                >
                    OK
                </button>
            </div>
        </section>
    );
};

export default Scanner;
