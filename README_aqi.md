# 🌫️ Air Quality Index (AQI) Prediction — Machine Learning + Streamlit App

> **An end-to-end ML pipeline that predicts Air Quality Index from pollutant measurements across Indian cities and stations — comparing Linear Regression, Random Forest, and XGBoost — with a live Streamlit web app for real-time AQI forecasting.**

---

## 📌 Project Overview

Air pollution is one of the biggest public health crises of our time. Government agencies, urban planners, and health authorities need reliable AQI forecasts to issue health advisories and plan pollution control measures. This project builds a complete predictive system — from raw sensor data to a deployed interactive web application.

**Analyst:** Jawad Khan — Aspiring Data Scientist  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Jawad%20Khan-blue?logo=linkedin)](https://www.linkedin.com/in/jawad-khan-133755408)
[![GitHub](https://img.shields.io/badge/GitHub-jawad--khan710-black?logo=github)](https://github.com/jawad-khan710)

---

## 🎯 Problem Statement

Can we accurately predict the Air Quality Index for a given station based on real-time pollutant concentration measurements? This project trains and compares multiple ML models on India's national air quality dataset, then deploys the best model as an interactive web app.

---

## 🚀 Live Demo

```bash
streamlit run app.py
```

The Streamlit app allows users to input pollutant values and instantly receive a predicted AQI with health category classification.

---

## 📂 Project Structure

```
aqi-prediction/
│
├── app.py                          # Streamlit web application
├── AQI_project_Notebook.ipynb      # Full ML pipeline notebook
├── xgb_model.pkl                   # Saved XGBoost model (joblib)
├── station_day.csv                 # Daily pollutant readings per station
├── station_hour.csv                # Hourly pollutant readings per station
├── city_day.csv                    # Daily aggregated city-level data
├── city_hour.csv                   # Hourly aggregated city-level data
├── stations.csv                    # Station metadata (name, city, state)
├── requirements.txt                # Python dependencies
└── README.md                       # Project documentation
```

> ⚠️ **Dataset Note:** Datasets are from [Kaggle — Air Quality Data in India](https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india). Download and place all CSVs in the root folder.

---

## 🗃️ Dataset

| File | Description |
|------|-------------|
| `station_day.csv` | Daily pollutant readings per monitoring station |
| `stations.csv` | Station metadata — StationId, StationName, City, State |
| `city_day.csv` | Daily city-level aggregated readings |
| `city_hour.csv` | Hourly city-level readings |
| `station_hour.csv` | Hourly station-level readings |

**Merged Dataset** (station_day + stations on StationId):
- Covers **multiple states and cities across India**
- **Target Variable:** `AQI` (Air Quality Index, range 0–500+)

---

## 🔧 Tech Stack

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0-lightblue?logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-1.26-orange?logo=numpy)
![Scikit-learn](https://img.shields.io/badge/Scikit--Learn-1.4-red?logo=scikit-learn)
![XGBoost](https://img.shields.io/badge/XGBoost-2.0-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-LSTM-orange?logo=tensorflow)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-red?logo=streamlit)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.8-blueviolet)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-teal)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)

---

## 🔄 Project Workflow

```
5 CSV Datasets
      ↓
1. Data Merging
   • station_day + stations → merged on StationId (left join)
      ↓
2. Data Cleaning
   • No duplicate rows found
   • Removed rows with missing AQI (target variable)
   • Dropped Xylene column (>60% missing)
   • Dropped AQI_Bucket (derived from target — data leakage risk)
   • Filled remaining numerical nulls with median (robust to skew)
   • Filled Status nulls with mode
      ↓
3. Outlier Handling
   • IQR clipping applied to all numerical columns
   • No extreme outliers found post-clipping
      ↓
4. Feature Engineering
   • Created lag features: AQI_lag1, AQI_lag7 (time-series awareness)
   • One-Hot Encoding on StationId, City, State
   • Dropped Date, StationName, Status (non-predictive)
      ↓
5. Time-Series Aware Train/Test Split
   • 80/20 chronological split (no data leakage)
      ↓
6. Model Training & Comparison
   ┌─────────────────────────────────────────┐
   │ Linear Regression     → baseline         │
   │ Random Forest         → ensemble trees   │
   │ XGBoost (500 trees)   → best performer   │
   │ LSTM (TensorFlow)     → deep learning    │
   └─────────────────────────────────────────┘
      ↓
7. Model Saving
   • Best model (XGBoost) saved as xgb_model.pkl via joblib
      ↓
8. Streamlit Deployment
   • Live app loads xgb_model.pkl
   • User inputs pollutant values → real-time AQI prediction
```

---

## 🤖 Models Compared

| Model | Configuration | Notes |
|-------|--------------|-------|
| **Linear Regression** | Default | Baseline — assumes linear relationships |
| **Random Forest** | 200 trees, max_depth=15 | Strong ensemble performance |
| **XGBoost** ⭐ | 500 trees, lr=0.05, max_depth=8, subsample=0.8 | Best performer — saved as production model |
| **LSTM** | TensorFlow/Keras + Early Stopping + ReduceLROnPlateau | Deep learning approach for sequential patterns |

**Evaluation Metrics:** MAE, RMSE, R² Score

---

## 📊 Key EDA Insights

| Finding | Detail |
|---------|--------|
| **Seasonal pattern** | AQI is significantly higher in winter, lower in summer — strong seasonal cycle |
| **Highest AQI station** | Ahmedabad stations show the highest average AQI |
| **Right-skewed distribution** | Most pollutants are right-skewed → median imputation chosen over mean |
| **AQI range** | Values span 0–500+, covering Good → Severe categories |
| **Key correlators** | PM2.5, PM10, NO2, NOx show the strongest correlation with AQI |

---

## 🌐 Streamlit App Features

- Input fields for all 11 pollutants (PM2.5, PM10, NO, NO2, NOx, NH3, CO, SO2, O3, Benzene, Toluene)
- City and State selection dropdowns
- Instant AQI prediction using the saved XGBoost model
- AQI health category classification (Good / Satisfactory / Moderate / Poor / Very Poor / Severe)

---

## 🚀 Future Improvements

- [ ] Integrate real-time API data (OpenAQ or CPCB India)
- [ ] Add weather features (temperature, humidity, wind speed)
- [ ] Deploy on **Streamlit Cloud** for public access
- [ ] Build LSTM forecasting for next 7-day AQI prediction
- [ ] Add city-level comparison map using Plotly

---

## ⚙️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/jawad-khan710/aqi-prediction.git
cd aqi-prediction

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download datasets from Kaggle
# https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india
# Place all 5 CSV files in the root folder

# 4. Run the notebook (optional — model already saved)
jupyter notebook AQI_project_Notebook.ipynb

# 5. Launch the Streamlit app
streamlit run app.py
```

---

## 📬 Connect with Me

> *This project is part of my Data Science & Machine Learning portfolio.*  
> *Open to feedback, collaboration, and opportunities!*

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://www.linkedin.com/in/jawad-khan-133755408)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?logo=github)](https://github.com/jawad-khan710)
