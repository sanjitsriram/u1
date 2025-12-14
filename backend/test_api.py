"""
Simple test script for IntelliFresh API
Usage: python test_api.py <image_path> <fruit_name>
Example: python test_api.py test_apple.jpg apple
"""

import sys
import requests
import json
from pathlib import Path

def test_api(image_path, fruit_name="apple"):
    """Test the IntelliFresh API with an image"""
    
    # API endpoint
    url = "http://localhost:8000/api/analyze"
    
    # Check if image exists
    if not Path(image_path).exists():
        print(f"❌ Error: Image file not found: {image_path}")
        return
    
    print(f"📤 Uploading image: {image_path}")
    print(f"🍎 Fruit type: {fruit_name}")
    print(f"🌐 API endpoint: {url}")
    print("-" * 60)
    
    try:
        # Prepare the request
        with open(image_path, 'rb') as image_file:
            files = {'image': image_file}
            data = {'fruit': fruit_name}
            
            # Send request
            response = requests.post(url, files=files, data=data)
        
        # Check response
        if response.status_code == 200:
            result = response.json()
            print_results(result)
        else:
            print(f"❌ Error: HTTP {response.status_code}")
            print(response.text)
    
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to backend server.")
        print("💡 Make sure the FastAPI server is running:")
        print("   cd backend")
        print("   python main.py")
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def print_results(result):
    """Pretty print the API results"""
    
    if not result.get('success', False):
        print("❌ Analysis failed:")
        print(f"   {result.get('error', 'Unknown error')}")
        return
    
    print("✅ Analysis successful!")
    print("\n" + "=" * 60)
    print(f"  FRESHNESS ANALYSIS - {result['fruit'].upper()}")
    print("=" * 60)
    
    # Sensor Readings
    print("\n📊 SENSOR READINGS:")
    readings = result['sensor_readings']
    print(f"   MQ135 (VOC):     {readings['mq135']:.1f} ppm")
    print(f"   MQ3 (Ethanol):   {readings['mq3']:.1f} ppm")
    print(f"   Temperature:     {readings['temperature']:.1f}°C")
    print(f"   Humidity:        {readings['humidity']:.1f}%")
    
    # Descriptions
    if 'descriptions' in result:
        desc = result['descriptions']
        print("\n📝 INTERPRETATION:")
        print(f"   MQ135: {desc['mq135']}")
        print(f"   MQ3: {desc['mq3']}")
        print(f"   Temperature: {desc['temperature']}")
        print(f"   Humidity: {desc['humidity']}")
    
    # Classification
    print("\n🎯 CLASSIFICATION:")
    final = result['final_category'].upper()
    
    # Color coding for terminal (ANSI)
    colors = {
        'FRESH': '\033[92m',      # Green
        'PARTIAL': '\033[93m',    # Yellow
        'SPOILED': '\033[91m'     # Red
    }
    reset = '\033[0m'
    color = colors.get(final, '')
    
    print(f"   Final Status: {color}{final}{reset}")
    print(f"   Shelf Life: {result['shelf_life_days']:.1f} days")
    
    # Model info
    if result.get('model_category'):
        print("\n🤖 MODEL PREDICTIONS:")
        print(f"   Model Category: {result['model_category'].upper()}")
        if 'confidence' in result:
            print(f"   Confidence: {result['confidence']*100:.1f}%")
        if 'model_probabilities' in result:
            probs = result['model_probabilities']
            print(f"   Probabilities:")
            print(f"     Fresh:   {probs.get('fresh', 0)*100:.1f}%")
            print(f"     Partial: {probs.get('partial', 0)*100:.1f}%")
            print(f"     Spoiled: {probs.get('spoiled', 0)*100:.1f}%")
    
    # Sensor scores
    if 'sensor_scores' in result:
        print("\n📈 SENSOR SCORES:")
        scores = result['sensor_scores']
        print(f"   Fresh:   {scores.get('fresh', 0)} indicators")
        print(f"   Partial: {scores.get('partial', 0)} indicators")
        print(f"   Spoiled: {scores.get('spoiled', 0)} indicators")
    
    # Reason
    if result.get('reason'):
        print(f"\n💡 Note: {result['reason']}")
    
    print("\n" + "=" * 60)

def test_health_check():
    """Test if the API is running"""
    try:
        response = requests.get("http://localhost:8000/")
        if response.status_code == 200:
            data = response.json()
            print("✅ Backend is online")
            print(f"   Status: {data.get('status')}")
            print(f"   Service: {data.get('service')}")
            print(f"   Model loaded: {data.get('model_loaded')}")
            return True
        else:
            print("⚠️ Backend returned unexpected status")
            return False
    except:
        print("❌ Backend is offline")
        return False

def test_fruits_list():
    """Get list of supported fruits"""
    try:
        response = requests.get("http://localhost:8000/api/fruits")
        if response.status_code == 200:
            data = response.json()
            print(f"\n✅ Supported fruits ({data['count']}):")
            fruits = data['fruits']
            # Print in columns
            for i in range(0, len(fruits), 5):
                row = fruits[i:i+5]
                print("   " + ", ".join(row))
            return True
    except:
        return False

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  IntelliFresh API Test Tool")
    print("=" * 60 + "\n")
    
    # Health check
    print("🔍 Checking backend status...")
    if not test_health_check():
        print("\n💡 Start the backend with: python main.py")
        sys.exit(1)
    
    # List fruits
    test_fruits_list()
    
    print("\n" + "-" * 60 + "\n")
    
    # Test with image if provided
    if len(sys.argv) >= 2:
        image_path = sys.argv[1]
        fruit_name = sys.argv[2] if len(sys.argv) >= 3 else "apple"
        test_api(image_path, fruit_name)
    else:
        print("📝 Usage:")
        print(f"   python {sys.argv[0]} <image_path> [fruit_name]")
        print("\n📝 Example:")
        print(f"   python {sys.argv[0]} test_apple.jpg apple")
        print(f"   python {sys.argv[0]} banana.png banana")
