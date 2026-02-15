from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)  # Allow frontend to talk to Flask backend

# MySQL Configuration
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "landslide"
}

@app.route('/store-data', methods=['POST'])
def store_data():
    try:
        data = request.json
        moisture = data.get("moisture")
        rainfall = data.get("rainfall")
        vibration = data.get("vibration")
        risk = data.get("risk")

        if None in [moisture, rainfall, vibration, risk]:
            return jsonify({"error": "Missing values!"}), 400

        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        query = "INSERT INTO sensor_data (column1, column2, column3, column4) VALUES (%s, %s, %s, %s)"
        values = (moisture, rainfall, vibration, risk)
        cursor.execute(query, values)
        conn.commit()

        cursor.close()
        conn.close()
        return jsonify({"message": "Data stored successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/get-data', methods=['GET'])
def get_data():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM monitoring_data ORDER BY timestamp DESC LIMIT 10")
        data = cursor.fetchall()

        cursor.close()
        conn.close()
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
