# 🌫️ SmogSense-AI-Forecaster
**Real-Time AI Urban Air Quality & Smog Hazard Forecaster**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Random%20Forest-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)

**SmogSense-AI-Forecaster** is an end-to-end Machine Learning web application that predicts urban air toxicity and smog hazard levels using atmospheric and pollutant telemetry. Built as a full-stack environmental intelligence platform, it integrates live city weather/AQI APIs (**Open-Meteo**), a **Scikit-Learn Random Forest** inference engine, an interactive **Streamlit** dashboard, and persistent **SQLite** audit logging.

---

## ✨ Key Features
- **🌐 Live City Telemetry Auto-Fill (Open-Meteo API):** Fetches real-time air quality (`PM2.5`, `PM10`, `NO2`, `SO2`, `O3`) and weather (`Temperature`, `Humidity`, `Wind Speed`) for preset cities (Lahore, Karachi, Islamabad, Delhi, Zurich) with zero API key required.
- **🎛️ Interactive "What-If" Smog Simulator:** Manual sliders let users simulate localized pollution spikes across custom monitoring stations.
- **🧠 Multi-Class ML Hazard Classification:** Categorizes atmospheric conditions into **5 hazard severity levels** with probability confidence scores.
- **🗄️ Persistent SQLite Audit Database:** Automatically timestamps and logs every prediction into `smogsense_logs.db`.

---

## 🏗️ System Architecture

```text
Open-Meteo Live API  ──┐
                       ├──► Streamlit Dashboard (app.py) ──► Random Forest (smogsense_model.pkl) ──► SQLite (smogsense_logs.db)
Manual UI Sliders    ──┘
```

---

## 📊 Dataset & Model Specifications
- **Dataset:** Air Quality and Health Impact Dataset (`5,811` records)
- **Algorithm:** Random Forest Classifier (`n_estimators=100`, `random_state=42`)
- **Train / Test Split:** 80% Training (`4,648` records) / 20% Testing (`1,163` records)
- **Test Accuracy:** **81.94%**

### Input Predictors (8 Features)
| Feature | Unit | Description |
| :--- | :--- | :--- |
| `PM2_5` | µg/m³ | Fine particulate matter (primary driver of urban smog) |
| `PM10` | µg/m³ | Coarse particulate matter & dust |
| `NO2` | ppb | Nitrogen Dioxide from vehicular/industrial combustion |
| `SO2` | ppb | Sulfur Dioxide from fossil fuel burning |
| `O3` | ppb | Ground-level Ozone |
| `Temperature` | °C | Ambient air temperature |
| `Humidity` | % | Relative humidity |
| `WindSpeed` | m/s | Surface wind speed affecting pollutant dispersion |

### Target Classes (`HealthImpactClass`)
- `0` — **Very High Hazard (Severe Smog)**
- `1` — **High Hazard (Unhealthy Air)**
- `2` — **Moderate Hazard (Sensitive Groups)**
- `3` — **Low Hazard (Acceptable)**
- `4` — **Very Low Hazard (Clean Air)**

---

## 📂 Repository Structure
```text
SmogSense-Air-Quality-Predictor/
├── app.py                 # Streamlit frontend & Open-Meteo API integration
├── database.py            # SQLite3 database initialization & logging handlers
├── train_model.py         # Model training & evaluation pipeline
├── smogsense_model.pkl    # Serialized Random Forest model
├── metrics.json           # Model accuracy & dataset metadata
├── smogsense_logs.db      # SQLite database storing station logs
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## 🚀 Local Setup & Installation

```bash
# 1. Clone the repository
git clone [https://github.com/emanmaqsoodawan/SmogSense-Air-Quality-Predictor.git](https://github.com/emanmaqsoodawan/SmogSense-Air-Quality-Predictor.git)
cd SmogSense-Air-Quality-Predictor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the Streamlit application
streamlit run app.py
```
