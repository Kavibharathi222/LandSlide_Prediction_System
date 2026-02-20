# 🌍 Landslide Prediction System
## 📌 Overview
This project is a real-time Early Warning System (EWS) that uses IoT sensors to monitor landslide-prone areas. 
Data is captured via hardware nodes, transmitted to a cloud platform, and processed by a Machine Learning model to predict risk levels in real-time.
## 🏗️ System Architecture
The system is divided into three distinct layers:

**Perception Layer (Hardware)**: Sensors (Rainfall, Soil Moisture, MPU6050 Gyroscope) simulate a landslide environment and capture geological shifts.

**Transmission Layer (Cloud)**: An ESP32/NodeMCU microcontroller pushes data to the cloud (Firebase) via HTTP protocols.

**Application Layer (ML Engine)**: A Python-based backend retrieves cloud data, performs inference using a trained Random Forest model, and triggers alerts.

## 🛠️ Tech Stack
**Hardware**: ESP32 / NodeMCU,  Soil Moisture Sensor, Vibrartion Sensor.

**Cloud/IoT**: Firebase.

**ML Framework**: Scikit-learn, Pandas, Randomforest Classifier .

**Backend**: Python (Flask/FastAPI for deployment).

## ⚙️ Methodology
**1. Real-time Data Retrieval (Firebase)** <br>
Instead of standard polling, we use a listener or a focused get() request to retrieve the latest sensor "heartbeat" from the cloud

**2. Machine Learning Approach** <br>
**Preprocessing**: Real-time data is normalized using the same StandardScaler parameters used during model training.

**Model**: The Random Forest Classifier handles the non-linear relationship between soil saturation and slope instability.

**Inference Logic**: * Class 0 (Low): Normal conditions.

## 📊 Results
**Accuracy**: 94% classification accuracy.

**Latency**: Firebase's WebSockets allow for sub-second data synchronization.

**Feature Importance**: Rainfall (mm) and Slope Tilt (degrees) were the highest weighted features.
