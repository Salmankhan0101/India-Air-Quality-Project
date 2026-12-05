# AQI Prediction – GitHub Deployment

This web app is based on `AQI_Prediction_Pipeline.ipynb`. It predicts numeric AQI using City, pollutant readings and date features.

## Folder structure
```text
AQI_Prediction/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/index.html
└── model/
    ├── aqi_model.pkl
    └── model_meta.json
```

## 1. Create model files
1. Keep `city_day.csv` beside your notebook.
2. Run the notebook cells from top to bottom.
3. Run the final model-save cell. It creates `model/aqi_model.pkl` and `model/model_meta.json`.
4. Copy the complete `model` folder into this project.

The app reads the exact feature order, pollutant names and city names saved by your notebook.

## 2. Test on Windows
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

**Important:** Use the same scikit-learn version for deployment that was used to save the model. Check the `sklearn version` printed by your notebook and pin that exact version in `requirements.txt`, for example `scikit-learn==1.6.1` only if that is the version printed.

## 3. Push to GitHub
Create an empty GitHub repository, then run these commands in this folder:
```bash
git init
git add .
git commit -m "AQI prediction deployment"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the URL with your own repository URL.

## 4. Deploy on Streemlit
1. Render → New + → Web Service.
2. Connect GitHub and choose this repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Click Deploy.

Both model files must be present in the GitHub `model` folder. Do not upload your virtual environment. This is an educational prediction project, not an official live AQI service.
