# 🌫️ AQI Predictor — Streamlit Deployment

## Folder structure
```
aqi_streamlit_app/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
└── model/
    ├── aqi_model.pkl        <-- notebook se bani file yahan rakhein
    └── model_meta.json      <-- notebook se bani file yahan rakhein
```

## Step 1: Model files (already included ✅)
`model/aqi_model.pkl` (RandomForest, ~32 MB) aur `model/model_meta.json` is folder mein pehle se hain.
Agar notebook dobara run karo to nayi files yahin `model/` mein replace kar dena.

## Step 2: scikit-learn version (already set ✅)
Model scikit-learn **1.9.1** mein bana hai aur `requirements.txt` mein wahi pin hai. Notebook dobara run karo to `model_meta.json` ka `sklearn_version` dekh ke pin update karna.

## Step 3: Local test
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Step 4: Streamlit Community Cloud par deploy (free)
1. GitHub par naya repo banayein aur ye saari files push karein (`model/` folder ke saath).
   - `.pkl` file 100 MB se chhoti honi chahiye (notebook compress=3 use karta hai, aam taur par chhoti hoti hai).
2. https://share.streamlit.io par GitHub se login karein.
3. **Create app** → repo, branch (`main`) select karein → Main file path: `app.py`.
4. **Advanced settings** mein Python version wahi rakhein jo notebook mein tha (3.10–3.12 theek rahega).
5. **Deploy** dabayein. 2–5 minute mein link mil jayega.

## Common errors
| Error | Wajah / Solution |
|---|---|
| `InconsistentVersionWarning` ya `AttributeError` model load par | sklearn version mismatch, Step 2 dekhein |
| `ModuleNotFoundError: xgboost` | Sirf tab jab nayi training mein XGBoost best nikle; tab requirements.txt mein `xgboost` add karein |
| `model/aqi_model.pkl nahi mili` | `model/` folder GitHub par push hua ya nahi check karein |


https://india-air-quality-project-yaayl7winbuyxvw8d7p9mj.streamlit.app/
