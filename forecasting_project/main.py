from fastapi import FastAPI
import pandas as pd
import joblib

app = FastAPI()

forecast_df = pd.read_csv(
    "future_forecast.csv"
)

model = joblib.load(
    "xgboost_model.pkl"
)

@app.get("/")
def home():

    return {
        "message": "Sales Forecasting API Running"
    }

@app.get("/forecast")
def get_forecast():

    return forecast_df.to_dict(
        orient='records'
    )