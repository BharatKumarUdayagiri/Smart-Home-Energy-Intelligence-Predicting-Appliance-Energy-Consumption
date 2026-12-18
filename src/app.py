from pathlib import Path
import json
import joblib
import pandas as pd
import streamlit as st
from datetime import date, time

ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = ROOT / "modals" / "energy_model.joblib"
METADATA_PATH = ROOT / "modals" / "metadata.json"

st.set_page_config(
    page_title="Smart Home Energy Forecast",
    page_icon="⚡",
    layout="centered"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

metadata = json.loads(METADATA_PATH.read_text())

defaults = metadata["defaults"]
features = metadata["features"]

st.title("⚡ Smart Home Energy Forecast")
st.write(
    "Change the household conditions below to predict "
    "appliance energy consumption for the next 10 minutes."
)

st.info("Enter the latest available readings. The model predicts the next interval.")

with st.form("prediction_form"):

    st.subheader("Recent energy consumption")

    current = st.number_input(
        "Current consumption (Wh)",
        min_value=0.0,
        value=float(defaults["current_wh"])
    )

    lag10 = st.number_input(
        "Consumption 10 minutes ago (Wh)",
        min_value=0.0,
        value=float(defaults["lag_10_wh"])
    )

    lag20 = st.number_input(
        "Consumption 20 minutes ago (Wh)",
        min_value=0.0,
        value=float(defaults["lag_20_wh"])
    )

    st.subheader("Indoor conditions")

    kt = st.number_input(
        "Kitchen temperature (°C)",
        value=float(defaults["kitchen_temp"])
    )

    kh = st.number_input(
        "Kitchen humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=float(defaults["kitchen_humidity"])
    )

    lt = st.number_input(
        "Living room temperature (°C)",
        value=float(defaults["living_temp"])
    )

    lh = st.number_input(
        "Living room humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=float(defaults["living_humidity"])
    )

    st.subheader("Time information")

    selected_date = st.date_input("Date", value=date.today())
    selected_time = st.time_input("Time", value=time(12, 0))

    submitted = st.form_submit_button(
        "Forecast Energy Consumption",
        use_container_width=True
    )

if submitted:

    input_data = {
        "current_wh": current,
        "lag_10_wh": lag10,
        "lag_20_wh": lag20,
        "recent_mean_wh": (current + lag10 + lag20) / 3,
        "kitchen_temp": kt,
        "kitchen_humidity": kh,
        "living_temp": lt,
        "living_humidity": lh,
        "hour": selected_time.hour + selected_time.minute / 60,
        "weekday": selected_date.weekday()
    }

    input_df = pd.DataFrame(
        [input_data],
        columns=features
    )

    prediction = float(model.predict(input_df)[0])

    baseline = current

    st.success("Prediction completed!")

    st.metric(
        "Random Forest Forecast",
        f"{prediction:.2f} Wh"
    )

    st.metric(
        "Persistence Baseline",
        f"{baseline:.2f} Wh"
    )

    difference = prediction - baseline

    st.write(
        f"Difference from current consumption: {difference:+.2f} Wh"
    )

    st.caption(
        "The Random Forest prediction is the model estimate for "
        "the next 10-minute interval. Results depend on the "
        "quality and range of the input readings."
    )
