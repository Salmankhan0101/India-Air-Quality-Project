import json
import os
from datetime import date

import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="AQI Predictor", page_icon="🌫️", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def find_file(filename):
    """model/ folder, root folder, ya repo ke kisi bhi subfolder mein file dhoondho."""
    for folder in (os.path.join(BASE_DIR, "model"), BASE_DIR):
        p = os.path.join(folder, filename)
        if os.path.exists(p):
            return p
    for root, _, files in os.walk(BASE_DIR):
        if filename in files:
            return os.path.join(root, filename)
    return os.path.join(BASE_DIR, "model", filename)


MODEL_PATH = find_file("aqi_model.pkl")
META_PATH = find_file("model_meta.json")

DEFAULT_POLLUTANTS = ["PM2.5", "PM10", "NO", "NO2", "NOx", "NH3",
                      "CO", "SO2", "O3", "Benzene", "Toluene"]
UNITS = {"CO": "mg/m³"}  # baaki sab µg/m³


# ---------- Loaders ----------
@st.cache_resource(show_spinner="Model load ho raha hai...")
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_meta():
    with open(META_PATH) as f:
        return json.load(f)


def aqi_bucket(aqi: float):
    """Indian CPCB AQI categories -> (label, color, advice)"""
    if aqi <= 50:
        return "Good", "#2e7d32", "Hawa saaf hai. Bahar jaana safe hai."
    if aqi <= 100:
        return "Satisfactory", "#7cb342", "Sensitive logon ko halki takleef ho sakti hai."
    if aqi <= 200:
        return "Moderate", "#f9a825", "Asthma/dil ke mareez savdhaan rahein."
    if aqi <= 300:
        return "Poor", "#ef6c00", "Lambe time bahar rehne se saans ki dikkat ho sakti hai."
    if aqi <= 400:
        return "Very Poor", "#d84315", "Bahar ki activity kam karein, mask pehnein."
    return "Severe", "#b71c1c", "Health emergency jaisa level. Ghar ke andar rahein."


def add_date_features(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    d["Date"] = pd.to_datetime(d["Date"])
    d["Month_sin"] = np.sin(2 * np.pi * d["Date"].dt.month / 12)
    d["Month_cos"] = np.cos(2 * np.pi * d["Date"].dt.month / 12)
    d["DayOfWeek"] = d["Date"].dt.dayofweek
    return d


# ---------- Startup checks ----------
if not (os.path.exists(MODEL_PATH) and os.path.exists(META_PATH)):
    st.error(
        "`model/aqi_model.pkl` ya `model/model_meta.json` nahi mili. "
        "Ye dono files GitHub repo ke `model/` folder mein honi chahiye."
    )
    with st.expander("🔍 Debug: app ko kya kya mila"):
        st.write("App folder:", BASE_DIR)
        st.write("aqi_model.pkl exists:", os.path.exists(MODEL_PATH))
        st.write("model_meta.json exists:", os.path.exists(META_PATH))
        listing = []
        for root, dirs, files in os.walk(BASE_DIR):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for f in files:
                p = os.path.join(root, f)
                listing.append(f"{os.path.relpath(p, BASE_DIR)}  ({os.path.getsize(p)/1e6:.2f} MB)")
        st.code("\n".join(sorted(listing)) or "(kuch nahi mila)")
    st.stop()

try:
    model = load_model()
    meta = load_meta()
except Exception as e:
    st.error(f"Model load nahi hua: {e}")
    st.info("Sabse common wajah: scikit-learn ka version alag hona. "
            "requirements.txt mein wahi version pin karein jo model_meta.json mein `sklearn_version` hai.")
    st.stop()

FEATURES = meta["features"]
POLLUTANTS = meta.get("pollutants", DEFAULT_POLLUTANTS)
CITIES = meta["cities"]
MEDIANS = meta.get("pollutant_medians", {})
METRICS = meta.get("metrics_test", {})

# sklearn version mismatch warning
try:
    import sklearn
    if meta.get("sklearn_version") and sklearn.__version__ != meta["sklearn_version"]:
        st.warning(
            f"Model scikit-learn **{meta['sklearn_version']}** mein bana tha, "
            f"yahan **{sklearn.__version__}** chal raha hai. Predictions galat ya error aa sakta hai. "
            "requirements.txt mein version pin karein."
        )
except Exception:
    pass

# ---------- Sidebar ----------
with st.sidebar:
    st.header("📊 Model Info")
    st.write(f"**Model:** {meta.get('best_model', 'N/A')}")
    if METRICS:
        c1, c2 = st.columns(2)
        c1.metric("R²", METRICS.get("R2", "-"))
        c2.metric("RMSE", METRICS.get("RMSE", "-"))
        st.metric("MAE", METRICS.get("MAE", "-"))
    st.caption(f"Cities supported: {len(CITIES)}")

# ---------- Main ----------
st.title("🌫️ City-wise AQI Predictor")
st.caption("Pollutant levels + city + date se Air Quality Index predict karein.")

tab1, tab2 = st.tabs(["🎯 Single Prediction", "📁 Batch (CSV)"])

# ===== Tab 1 =====
with tab1:
    col_a, col_b = st.columns(2)
    city = col_a.selectbox("City", CITIES, index=CITIES.index("Delhi") if "Delhi" in CITIES else 0)
    sel_date = col_b.date_input("Date", value=date.today())

    st.subheader("Pollutant levels")
    st.caption("Default values dataset ka median hain. Jo pata ho wo badal dein.")

    values = {}
    cols = st.columns(4)
    for i, p in enumerate(POLLUTANTS):
        default = float(MEDIANS.get(p, 0.0))
        unit = UNITS.get(p, "µg/m³")
        values[p] = cols[i % 4].number_input(
            f"{p} ({unit})", min_value=0.0, value=round(default, 2), step=1.0, key=f"in_{p}"
        )

    if st.button("🔮 Predict AQI", type="primary", use_container_width=True):
        row = {"City": city, "Date": sel_date, **values}
        X_new = add_date_features(pd.DataFrame([row]))[FEATURES]
        pred = float(model.predict(X_new)[0])
        pred = max(pred, 0.0)
        label, color, advice = aqi_bucket(pred)

        st.markdown(
            f"""
            <div style="padding:24px;border-radius:12px;background:{color};color:white;text-align:center;">
                <div style="font-size:18px;">Predicted AQI</div>
                <div style="font-size:56px;font-weight:700;line-height:1.1;">{pred:.0f}</div>
                <div style="font-size:24px;">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.info(advice)

# ===== Tab 2 =====
with tab2:
    st.write("CSV mein ye columns chahiye: **City, Date** + pollutant columns "
             f"({', '.join(POLLUTANTS)}). Missing pollutant values model khud fill kar lega.")

    template = pd.DataFrame([{"City": CITIES[0], "Date": str(date.today()),
                              **{p: MEDIANS.get(p, 0) for p in POLLUTANTS}}])
    st.download_button("⬇️ Sample template CSV", template.to_csv(index=False),
                       file_name="aqi_template.csv", mime="text/csv")

    up = st.file_uploader("CSV upload karein", type="csv")
    if up is not None:
        try:
            df_in = pd.read_csv(up)
            missing = [c for c in ["City", "Date"] if c not in df_in.columns]
            if missing:
                st.error(f"Ye columns missing hain: {missing}")
            else:
                for p in POLLUTANTS:
                    if p not in df_in.columns:
                        df_in[p] = np.nan
                X_b = add_date_features(df_in)[FEATURES]
                preds = np.clip(model.predict(X_b), 0, None)
                out = df_in.copy()
                out["Predicted_AQI"] = preds.round(1)
                out["AQI_Bucket"] = [aqi_bucket(v)[0] for v in preds]
                st.dataframe(out, use_container_width=True)
                st.download_button("⬇️ Results download karein", out.to_csv(index=False),
                                   file_name="aqi_predictions.csv", mime="text/csv")
        except Exception as e:
            st.error(f"CSV process nahi hui: {e}")

st.divider()
st.caption("Note: Ye ML model ka estimate hai, official CPCB reading nahi.")
