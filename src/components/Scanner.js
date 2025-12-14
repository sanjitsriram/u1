import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const Scanner = () => {
    const [selectedImage, setSelectedImage] = useState(null);
    const [selectedFruit, setSelectedFruit] = useState('apple');
    const [loading, setLoading] = useState(false);
    const navigate = useNavigate();

    const handleImageChange = (e) => {
        const file = e.target.files[0];
        if (file) {
            setSelectedImage(file);
        }
    };

    const handleOkClick = async () => {
        if (selectedImage) {
            setLoading(true);
            try {
                // Create FormData to send image and fruit type to backend
                const formData = new FormData();
                formData.append('image', selectedImage);
                formData.append('fruit', selectedFruit);
                
                // Send request to FastAPI backend
                const response = await fetch('http://localhost:8000/api/analyze', {
                    method: 'POST',
                    body: formData,
                });
                
                if (!response.ok) {
                    throw new Error('Backend request failed');
                }
                
                const data = await response.json();
                
                // Convert image to data URL for display
                const reader = new FileReader();
                reader.onloadend = () => {
                    navigate('/output', {
                        state: { 
                            imageUrl: reader.result,
                            analysisData: data
                        }
                    });
                };
                reader.readAsDataURL(selectedImage);
                
            } catch (error) {
                console.error('Error:', error);
                alert('Error connecting to backend. Make sure the FastAPI server is running on port 8000.');
            } finally {
                setLoading(false);
            }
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

                <div className="fruit-selector">
                    <label htmlFor="fruit-select">Select Fruit Type:</label>
                    <select 
                        id="fruit-select" 
                        value={selectedFruit} 
                        onChange={(e) => setSelectedFruit(e.target.value)}
                        className="fruit-select"
                    >
                        <option value="apple">Apple</option>
                        <option value="banana">Banana</option>
                        <option value="tomato">Tomato</option>
                        <option value="orange">Orange</option>
                        <option value="grapes">Grapes</option>
                        <option value="pear">Pear</option>
                        <option value="strawberry">Strawberry</option>
                        <option value="mango">Mango</option>
                        <option value="papaya">Papaya</option>
                        <option value="pineapple">Pineapple</option>
                        <option value="avocado">Avocado</option>
                        <option value="kiwi">Kiwi</option>
                        <option value="watermelon">Watermelon</option>
                        <option value="cantaloupe">Cantaloupe</option>
                        <option value="peach">Peach</option>
                        <option value="plum">Plum</option>
                        <option value="pomegranate">Pomegranate</option>
                        <option value="cherry">Cherry</option>
                        <option value="lemon">Lemon</option>
                        <option value="lime">Lime</option>
                        <option value="guava">Guava</option>
                        <option value="coconut">Coconut</option>
                        <option value="lychee">Lychee</option>
                        <option value="apricot">Apricot</option>
                        <option value="fig">Fig</option>
                    </select>
                </div>

                <button
                    onClick={handleOkClick}
                    className="btn btn-ok"
                    disabled={loading}
                >
                    {loading ? 'Analyzing...' : 'OK'}
                </button>
            </div>
        </section>
    );
};

export default Scanner;
