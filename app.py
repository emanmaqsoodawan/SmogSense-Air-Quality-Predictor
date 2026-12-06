import streamlit as st
import joblib
import json
import requests
import numpy as np
import pandas as pd
from database import init_db, log_prediction, fetch_logs

# Initialize SQLite database
init_db()

# Load trained model & metrics
model = joblib.load("smogsense_model.pkl")
with open("metrics.json") as f:
    metrics = json.load(f)

LABELS = {
    0: ("Very High Hazard (Severe Smog)", "error"),
    1: ("High Hazard (Unhealthy Air)", "error"),
    2: ("Moderate Hazard (Sensitive Groups)", "warning"),
    3: ("Low Hazard (Acceptable)", "success"),
    4: ("Very Low Hazard (Clean Air)", "success"),
}

CITIES = {
    "Custom / Manual Input": None,
    "Lahore, Pakistan": (31.5497, 74.3436),
    "Karachi, Pakistan": (24.8607, 67.0011),
    "Islamabad, Pakistan": (33.6844, 73.0479),
    "Delhi, India": (28.6139, 77.2090),
    "Zurich, Switzerland (Clean Reference)": (47.3769, 8.5417),
}

def fetch_live_sensor_data(lat, lon):
    aq_url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&current=pm10,pm2_5,nitrogen_dioxide,sulphur_dioxide,ozone"
    wx_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    aq = requests.get(aq_url, timeout=5).json()["current"]
    wx = requests.get(wx_url, timeout=5).json()["current"]
    return {
        "pm25": float(aq["pm2_5"]),
        "pm10": float(aq["pm10"]),
        "no2": float(aq["nitrogen_dioxide"]),
        "so2": float(aq["sulphur_dioxide"]),
        "o3": float(aq["ozone"]),
        "temp": float(wx["temperature_2m"]),
        "humidity": float(wx["relative_humidity_2m"]),
        "wind": float(wx["wind_speed_10m"]),
    }

st.set_page_config(page_title="SmogSense AI", layout="wide")
st.title("🌫️ SmogSense: AI Urban Air Quality & Hazard Forecaster")

# Top Metrics Banner
col1, col2, col3 = st.columns(3)
col1.metric("Model Accuracy", f"{metrics['accuracy']}%")
col2.metric("Training Dataset Size", f"{metrics['samples']} records")
col3.metric("Algorithm", "Random Forest Classifier")

tab1, tab2 = st.tabs(["🔍 Live Air Quality Analyzer", "🗄️ Station Database Logs"])

with tab1:
    st.subheader("Configure Parameters or Select Live Station")
    selected_city = st.selectbox("Auto-Fill Live Satellite/Weather Readings (Open-Meteo API)", list(CITIES.keys()))

    defaults = {"pm25": 120.0, "pm10": 180.0, "no2": 45.0, "so2": 20.0, "o3": 35.0, "temp": 22.0, "humidity": 65.0, "wind": 4.5}
    if CITIES[selected_city] is not None:
        try:
            lat, lon = CITIES[selected_city]
            defaults = fetch_live_sensor_data(lat, lon)
            st.success(f"Loaded live sensor data for **{selected_city}**!")
        except Exception as e:
            st.warning("Could not retrieve online readings; using slider fallback settings.")

    city = st.text_input("Monitoring Station / City Name", selected_city if selected_city != "Custom / Manual Input" else "Lahore - Gulberg Station")
    
    c1, c2 = st.columns(2)
    with c1:
        pm25 = st.slider("PM2.5 (µg/m³)", 0.0, 500.0, min(defaults["pm25"], 500.0))
        pm10 = st.slider("PM10 (µg/m³)", 0.0, 600.0, min(defaults["pm10"], 600.0))
        no2 = st.slider("NO2 (ppb)", 0.0, 200.0, min(defaults["no2"], 200.0))
        so2 = st.slider("SO2 (ppb)", 0.0, 150.0, min(defaults["so2"], 150.0))
    with c2:
        o3 = st.slider("Ozone O3 (ppb)", 0.0, 200.0, min(defaults["o3"], 200.0))
        temp = st.slider("Temperature (°C)", -5.0, 50.0, defaults["temp"])
        humidity = st.slider("Humidity (%)", 0.0, 100.0, defaults["humidity"])
        wind = st.slider("Wind Speed (m/s)", 0.0, 30.0, min(defaults["wind"], 30.0))

    if st.button("Analyze Air Quality", type="primary"):
        input_data = np.array([[pm10, pm25, no2, so2, o3, temp, humidity, wind]])
        pred_class = int(model.predict(input_data)[0])
        confidence = round(float(np.max(model.predict_proba(input_data))) * 100, 2)
        
        label_text, status_type = LABELS[pred_class]
        
        # Save to SQLite Database
        log_prediction(city, pm25, pm10, no2, temp, humidity, label_text, confidence)
        
        st.divider()
        getattr(st, status_type)(f"**Prediction:** {label_text} | **Confidence:** {confidence}%")
        st.caption("✅ Record automatically logged to SQLite database (`smogsense_logs.db`).")

with tab2:
    st.subheader("Saved Station Predictions (SQLite Database)")
    logs_df = fetch_logs()
    if logs_df.empty:
        st.info("No predictions logged yet. Run an analysis in the first tab!")
    else:
        st.dataframe(logs_df, use_container_width=True)
