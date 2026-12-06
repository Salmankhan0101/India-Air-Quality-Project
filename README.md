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

## Step 1: Model files copy karein
Notebook ka last section run karne par `model/aqi_model.pkl` aur `model/model_meta.json` bante hain.
Dono ko is folder ke `model/` mein daal dein.

## Step 2: scikit-learn version match karein (bahut zaroori)
`model/model_meta.json` kholein, `sklearn_version` dekhein (jaise `1.5.2`),
aur `requirements.txt` mein `scikit-learn==<wahi version>` likhein.
Agar best model XGBoost hai to `xgboost` rakhna zaroori hai.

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
| `ModuleNotFoundError: xgboost` | requirements.txt mein `xgboost` add karein |
| `model/aqi_model.pkl nahi mili` | `model/` folder GitHub par push hua ya nahi check karein |
