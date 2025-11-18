from flask import Flask
import mysql.connector
from config import DB_CONFIG

app = Flask(__name__)

@app.route("/")
def home():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("SELECT 'Hola desde MySQL!'")
        result = cursor.fetchone()
        return f"Aplicación Hola Mundo conectada a BD: {result[0]}"
    except Exception as e:
        return f"Error conectando a MySQL: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
