import json
import os
from datetime import date
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request

BASE = Path(__file__).resolve().parent
MODEL_PATH = BASE / "model" / "aqi_model.pkl"
META_PATH = BASE / "model" / "model_meta.json"

app = Flask(__name__)
model = None
meta = {}
load_error = None

try:
    model = joblib.load(MODEL_PATH)
    with open(META_PATH, encoding="utf-8") as f:
        meta = json.load(f)
except Exception as exc:
    load_error = f"Model files missing or could not load: {exc}"

POLLUTANTS = meta.get("pollutants", [
    "PM2.5", "PM10", "NO", "NO2", "NOx", "NH3",
    "CO", "SO2", "O3", "Benzene", "Toluene"
])

def prepare_input(form):
    chosen_date = pd.to_datetime(form["Date"])
    row = {"City": form["City"]}
    for col in POLLUTANTS:
        row[col] = float(form[col])
    row["Month_sin"] = float(np.sin(2 * np.pi * chosen_date.month / 12))
    row["Month_cos"] = float(np.cos(2 * np.pi * chosen_date.month / 12))
    row["DayOfWeek"] = int(chosen_date.dayofweek)
    features = meta["features"]
    return pd.DataFrame([[row[col] for col in features]], columns=features)

@app.route("/", methods=["GET", "POST"])
def home():
    cities = meta.get("cities", ["Delhi", "Mumbai", "Bengaluru", "Chennai"])
    defaults = {
        "PM2.5": 80, "PM10": 120, "NO": 20, "NO2": 30, "NOx": 40,
        "NH3": 15, "CO": 1, "SO2": 10, "O3": 25, "Benzene": 2, "Toluene": 3
    }
    prediction = None
    error = load_error
    if request.method == "POST" and not load_error:
        try:
            prediction = round(float(model.predict(prepare_input(request.form))[0]), 2)
        except Exception as exc:
            error = f"Prediction error: {exc}"
    return render_template("index.html", cities=cities, pollutants=POLLUTANTS,
                           defaults=defaults, prediction=prediction,
                           error=error, today=str(date.today()))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
