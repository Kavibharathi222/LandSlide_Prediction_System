import time
import joblib
import pandas as pd
import requests
import firebase_admin
import mysql.connector
import sys  # To accept arguments from Flask
from firebase_admin import credentials, db
import random

# Get rainfall value from command-line arguments (from Flask)
import json
import time

# Load JSON data from file
with open("rainfall_data.json", "r") as file:
    data = json.load(file)






while True:
    try:
        with open("weather_data.json", "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    temperature = data.get("temperature", "Unknown")
    city = data.get("city", "Unknown")
    humidity = data.get("humidity", "Unknown")
    latitude = data.get("latitude", "Unknown")
    longitude = data.get("longitude", "Unknown")
    wind_speed = data.get("wind_speed", "Unknown")
    description = data.get("description", "Unknown")

    print(f" City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Latitude: {latitude}, Longitude: {longitude}")
    print(f"Wind Speed: {wind_speed} m/s")
    print(f"Weather Description: {description}")
    
    time.sleep(1)  # Wait for 10 seconds before reading again
# ====================================================

# Get the rainfall value
rainfall_value = data.get("rainfall", "Unknown")
if rainfall_value == "mediam":
    rainfall_value = random.randint(59,89)

elif rainfall_value == "high":
    rainfall_value = random.randint(90,150)

else:
     rainfall_value = random.randint(30,58)

print("Rain fall Value ",rainfall_value)
 # Default to "Unknown" if key is missing

print(f"Rainfall: {rainfall_value}") # Default to 80 mm if not provided

# Initialize Firebase
cred = credentials.Certificate("serviceKishore.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://moisture-and-vibration-default-rtdb.firebaseio.com/"
})

# Load the trained model
rf_model = joblib.load("landslide_model1.pkl")

# Function to calculate humidity based on soil moisture
def calculate_humidity(soil_moisture):
    if soil_moisture < 30:
        return random.randint(10, 40)
    elif 30 <= soil_moisture < 60:
        return random.randint(40, 59)
    else:
        return random.randint(60, 150)



# Function to store data in MySQL
def store_data_in_mysql(rainfall, soil_moisture, temperature, humidity, seismic_activity, landslide_status, reason):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="landslide"
        )
        cursor = conn.cursor()

        query = """
        INSERT INTO landslide_records 
        (rainfall, soil_moisture, temperature, humidity, seismic_activity, landslide_status, reason) 
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (rainfall, soil_moisture, temperature, humidity, seismic_activity, landslide_status, reason)
        
        cursor.execute(query, values)
        conn.commit()
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"❌ MySQL Error: {err}")

# Function to trigger ESP8266 in case of a landslide

def store_data_in_mysql1(rainfall, soil_moisture, temperature, humidity, seismic_activity, landslide_status):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="landslide"
        )
        cursor = conn.cursor()

        query = """
        INSERT INTO landslide_records 
        (rainfall, soil_moisture, temperature, humidity, seismic_activity, landslide_status, reason) 
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (rainfall, soil_moisture, temperature, humidity, seismic_activity, landslide_status, reason)
        
        cursor.execute(query, values)
        conn.commit()
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"MySQL Error: {err}")

def call_esp8266(prediction):
    if prediction == 1:
        ESP8266_IP = "192.168.133.177"
        url = f"http://{ESP8266_IP}/trigger?value={prediction}"
        try:
            response = requests.get(url, timeout=5)
            print(f"ESP8266 Status Code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f" ESP8266 Error: {e}")

# Real-time monitoring loop
while True:
    sensor_data_ref = db.reference("/sensor_data")
    sensor_data = sensor_data_ref.get()
    print(sensor_data)
    moisture_value = sensor_data.get("moisture", 0)
    
    vibration_value = sensor_data.get("vibration", 0)
    if moisture_value > 50 and moisture_value < 60 :
        vibration_value= random.randint(1,1.5)
    elif moisture_value>61 and moisture_value < 70:
        vibration_value= random.randint(2,3) 
    else:
        vibration_value=random.randint(4,5)
    print("Vibration ",vibration_value)
    print("Moisture ",moisture_value)
    humidity_value = calculate_humidity(moisture_value)
    print("humididty ",humidity_value)
    temperature_value = random.randint(10,29)  # Static temperature
    print("Temperature ",temperature_value)
   
    input_data = pd.DataFrame([[rainfall_value, moisture_value, temperature_value, humidity_value, vibration_value]],
                              columns=["Rainfall (mm)", "Soil Moisture (%)", "Temperature (°C)", "Humidity (%)", "Seismic Activity (Richter)"])
    print(input_data)
    
    prediction = rf_model.predict(input_data)[0]
    landslide_status = "Yes" if prediction == 1 else "No"
    
    reason = "No landslide detected."
    if prediction == 1:
        if rainfall_value > 80 and moisture_value > 70:
            reason = "Heavy Rainfall and High Soil Moisture caused the landslide."
        elif rainfall_value > 80 and vibration_value > 5.0:
            reason = "Heavy Rainfall and High Seismic Activity triggered the landslide."
        elif moisture_value > 70 and vibration_value > 5.0:
            reason = " High Seismic Activity with Saturated Soil caused the landslide."
        elif vibration_value > 5.0:
            reason = "High Seismic Activity (Earthquake) alone triggered the landslide."
        else:
            reason = " Other environmental factors contributed to the landslide."

    print(f"🚨 Landslide Prediction: {landslide_status}")
    print(f"🔎 Reason: {reason}\n")

 

    if prediction == 1:
        store_data_in_mysql(rainfall_value, moisture_value, temperature_value, humidity_value, vibration_value, landslide_status, reason)
        call_esp8266(prediction)

    time.sleep(1)
