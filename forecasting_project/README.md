\# End-to-End Time Series Forecasting System



\## Objective

Forecast next 8 weeks of sales for each state using historical sales data.



\---



\# Dataset

Dataset contains:

\- State

\- Date

\- Total Sales

\- Category



\---



\# Data Preprocessing

Performed:

\- Date conversion

\- Missing value handling

\- Numeric conversion

\- Sorting by date



\---



\# Feature Engineering

Created:

\- Lag features (t-1, t-7, t-30)

\- Rolling mean

\- Rolling standard deviation

\- Day of week

\- Month

\- Holiday flag



\---



\# Models Implemented



\## 1. XGBoost

Used lag-based supervised learning for forecasting.



\## 2. SARIMA

Used statistical time-series forecasting with seasonality.



\## 3. Facebook Prophet

Handled trend and seasonality automatically.



\## 4. LSTM

Implemented deep learning sequential forecasting model.



\---



\# Model Evaluation

Used RMSE metric for comparison.



Best model selected automatically based on lowest RMSE.



\---



\# Forecasting

Generated next 8 weeks (56 days) sales forecast.



Forecast results saved in:

future\_forecast.csv



\---



\# REST API

Implemented FastAPI endpoint.



\## Run API



```bash

uvicorn main:app --reload

```



\## Swagger Docs

http://127.0.0.1:8000/docs



\---



\# Technologies Used

\- Python

\- Pandas

\- NumPy

\- XGBoost

\- Prophet

\- TensorFlow

\- Statsmodels

\- FastAPI



\---



\# Project Structure



forecasting\_project/

│

├── forecasting\_case\_study.ipynb

├── future\_forecast.csv

├── xgboost\_model.pkl

├── main.py

├── requirements.txt

└── README.md

