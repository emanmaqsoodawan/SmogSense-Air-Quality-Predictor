import sqlite3
from datetime import datetime
import pandas as pd

DB_NAME = "smogsense_logs.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS air_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_station TEXT,
            pm25 REAL,
            pm10 REAL,
            no2 REAL,
            temperature REAL,
            humidity REAL,
            hazard_level TEXT,
            confidence REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_prediction(city, pm25, pm10, no2, temp, humidity, hazard, confidence):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute('''
        INSERT INTO air_logs (city_station, pm25, pm10, no2, temperature, humidity, hazard_level, confidence, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (city, pm25, pm10, no2, temp, humidity, hazard, confidence, ts))
    conn.commit()
    conn.close()

def fetch_logs():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM air_logs ORDER BY id DESC", conn)
    conn.close()
    return df

# Initialize the database immediately when module is imported
init_db()
