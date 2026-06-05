import streamlit as st
import pandas as pd
import joblib

# Load model
@st.cache_resource
def load_model():
    return joblib.load("xgb_model.pkl")

model = load_model()
MODEL_COLUMNS = model.feature_names_in_.tolist()

st.set_page_config(
    page_title="AirPulse — AQI Prediction",
    page_icon="🌿",
    layout="wide"
)

st.title("🌿 AirPulse — Air Quality Index Prediction")
st.caption("Enter pollutant concentrations to get an instant AQI prediction.")

st.divider()

# Particulate Matter
st.subheader("🌫️ Particulate Matter")
col1, col2 = st.columns(2)

pm25 = col1.number_input(
    "PM2.5 (µg/m³)",
    min_value=0.0,
    value=50.0
)

pm10 = col2.number_input(
    "PM10 (µg/m³)",
    min_value=0.0,
    value=80.0
)

# Nitrogen Compounds
st.subheader("🧪 Nitrogen Compounds")
col3, col4, col5 = st.columns(3)

no = col3.number_input("NO (µg/m³)", min_value=0.0, value=20.0)
no2 = col4.number_input("NO₂ (µg/m³)", min_value=0.0, value=30.0)
nox = col5.number_input("NOx (µg/m³)", min_value=0.0, value=40.0)

# Other Pollutants
st.subheader("💨 Other Pollutants")
col6, col7, col8, col9 = st.columns(4)

nh3 = col6.number_input("NH₃ (µg/m³)", min_value=0.0, value=10.0)
co = col7.number_input("CO (mg/m³)", min_value=0.0, value=1.0)
so2 = col8.number_input("SO₂ (µg/m³)", min_value=0.0, value=15.0)
o3 = col9.number_input("O₃ (µg/m³)", min_value=0.0, value=25.0)

# VOCs
st.subheader("🧬 Volatile Organic Compounds")
col10, col11 = st.columns(2)

benzene = col10.number_input(
    "Benzene (µg/m³)",
    min_value=0.0,
    value=2.0
)

toluene = col11.number_input(
    "Toluene (µg/m³)",
    min_value=0.0,
    value=3.0
)

# Historical Context
st.subheader("📅 Historical Context")
col12, col13, col14 = st.columns(3)

aqi_lag1 = col12.number_input(
    "AQI — Previous Day",
    min_value=0.0,
    value=100.0
)

aqi_lag7 = col13.number_input(
    "AQI — Previous Week",
    min_value=0.0,
    value=110.0
)

station = col14.text_input(
    "Station ID",
    value="DL001"
)

st.divider()

if st.button(
    "⚡ Predict AQI",
    use_container_width=True,
    type="primary"
):

    row = {col: 0 for col in MODEL_COLUMNS}

    row["PM2.5"] = pm25
    row["PM10"] = pm10
    row["NO"] = no
    row["NO2"] = no2
    row["NOx"] = nox
    row["NH3"] = nh3
    row["CO"] = co
    row["SO2"] = so2
    row["O3"] = o3
    row["Benzene"] = benzene
    row["Toluene"] = toluene
    row["AQI_lag1"] = aqi_lag1
    row["AQI_lag7"] = aqi_lag7

    station_col = f"StationId_{station}"

    if station_col in row:
        row[station_col] = 1

    df = pd.DataFrame([row])

    prediction = model.predict(df)[0]
    aqi = float(prediction)

    st.divider()

    if aqi <= 50:
        st.success(
            f"🟢 Predicted AQI: {aqi:.1f} — Good\n\n"
            "Air quality is excellent."
        )

    elif aqi <= 100:
        st.success(
            f"🟡 Predicted AQI: {aqi:.1f} — Satisfactory"
        )

    elif aqi <= 200:
        st.warning(
            f"🟠 Predicted AQI: {aqi:.1f} — Moderate"
        )

    elif aqi <= 300:
        st.warning(
            f"🔴 Predicted AQI: {aqi:.1f} — Poor"
        )

    elif aqi <= 400:
        st.error(
            f"🔴 Predicted AQI: {aqi:.1f} — Very Poor"
        )

    else:
        st.error(
            f"☠️ Predicted AQI: {aqi:.1f} — Severe"
        )

    st.subheader("📊 Input Summary")

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("PM2.5", f"{pm25:.1f}")
    m2.metric("PM10", f"{pm10:.1f}")
    m3.metric("NO₂", f"{no2:.1f}")
    m4.metric("O₃", f"{o3:.1f}")