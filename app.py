from flask import Flask, render_template, request, jsonify, url_for, redirect
import subprocess
import os
import mysql.connector
import json
import requests
from datetime import datetime  
from config import API_KEY  

app = Flask(__name__)

WEATHER_API_URL = ""

icon_map = {
    "01d": "sunny.png", "01n": "moon.png",
    "02d": "cloudy.png", "02n": "cloudyMoon.png",
    "03d": "cloudy.png", "03n": "cloudyMoon.png",
    "04d": "cloudy.png", "04n": "cloudyMoon.png",
    "09d": "rainy.png", "09n": "nightRainy.png",
    "10d": "rainy.png", "10n": "nightRainy.png",
    "11d": "thunder.png", "11n": "thunder.png",
    "13d": "snowy.png", "13n": "snowy.png",
    "50d": "foggy.jpg", "50n": "foggy.jpg"
}



def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="landslide"
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/monitoring')
def monitoring():

    with open("weather_data.json", "r") as file:
        weather = json.load(file)

    # Get the rainfall value
    Humidity = weather.get("humidity", "Unknown")
    Temperature = weather.get("temperature", "Unknown")
    current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")  # Format: YYYY-MM-DD HH:MM:SS

    return render_template('montoring.html', humidity=Humidity, temperature=Temperature, current_time=current_time)

@app.route('/weather')
def weather_page():
    return render_template('weather.html')

@app.route('/get_weather', methods=['GET'])
def get_weather():
    city = request.args.get('city', 'New York')

    url = f"{WEATHER_API_URL}?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        weather_info = {
            'city': data.get('name', ''),
            'temperature': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'latitude': data['coord']['lat'],
            'longitude': data['coord']['lon'],
            'wind_speed': data['wind']['speed'],
            'icon': url_for('static', filename=f'images/{icon_map.get(data["weather"][0]["icon"], "default.png")}'),
            'description': data['weather'][0]['description']
        }
        weather_data = weather_info 

        json_files={
           'temperature': data['main']['temp'],
            'city': data.get('name', ''),
            'humidity': data['main']['humidity'], 
            'latitude': data['coord']['lat'],
            'longitude': data['coord']['lon'],
            'wind_speed': data['wind']['speed'], 
             'description': data['weather'][0]['description']
        }
        # print(json_file)

        # json_file_path = os.path.join(os.getcwd(), "weather_data.json")
        json_file_path = os.path.join(os.getcwd(), "weather_data.json")
        with open(json_file_path, 'w') as json_file:
             json.dump(json_files, json_file, indent=4)

# Save the extracted values to a JSON file
      
        # # Save the extracted values to a JSON file
        # with open(json_file_path, 'w') as json_file:
        #     json.dump(json_files, json_file, indent=4)

        print("Weather Details ",weather_data)
        return jsonify(weather_info)
    else:
        return jsonify({'error': 'City not found'}), 404

@app.route('/start-monitoring', methods=['POST'])
def start_monitoring():
    try:
        data = request.get_json()
        rainfall_value = data.get("rainfall")

        with open("rainfall_data.json", "w") as f:
            json.dump({"rainfall": rainfall_value}, f)

        script_path = os.path.abspath("monitor.py")
        subprocess.Popen(["python", script_path, str(rainfall_value)])

        return jsonify({"message": "Monitoring started successfully!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/records', methods=['GET'])
def get_records():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM landslide_records ORDER BY timestamp DESC")
    records = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(records)

@app.route('/database_records.html')
def records_page():
    return render_template('database_records.html')

@app.route('/current_values', methods=['GET'])
def get_current_values():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM landslide_records ORDER BY timestamp DESC LIMIT 1")
        record = cursor.fetchall()
        cursor.close()
        conn.close()

        if record:
            return jsonify(record)
        else:
            return jsonify({"message": "No data available"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
