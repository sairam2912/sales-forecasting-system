# End-to-End Time Series Forecasting System

## Objective
Build a production-ready forecasting system to predict the next 8 weeks of sales for each state using historical sales data.

---

# Dataset
The dataset contains:
- State
- Date
- Total Sales
- Category

---

# Problem Statement
Forecast the next 8 weeks of sales for each state while:
- handling missing values,
- handling seasonality and trend,
- selecting the best forecasting model automatically,
- exposing predictions through a REST API.

---

# Data Preprocessing
The following preprocessing steps were performed:
- Converted date column to datetime format
- Cleaned numeric sales values
- Handled missing values
- Sorted data chronologically
- Used time-series train/test split to avoid data leakage

---

# Feature Engineering
Implemented:
- Lag Features (t-1, t-7, t-30)
- Rolling Mean
- Rolling Standard Deviation
- Day of Week Feature
- Month Feature
- Holiday Flag

---

# Models Implemented

## 1. XGBoost
Machine learning forecasting model using lag-based features.

## 2. SARIMA
Statistical forecasting model with seasonality support.

## 3. Facebook Prophet
Forecasting model designed for trend and seasonality handling.

## 4. LSTM
Deep learning sequential forecasting model.

---

# Model Evaluation
Models were evaluated using RMSE (Root Mean Squared Error).

The best model was selected automatically based on the lowest RMSE value.

---

# Forecasting
Generated next 8 weeks (56 days) sales forecast.

Forecast results are stored in:

```bash
future_forecast.csv
```

---

# REST API
Implemented FastAPI-based REST API to expose predictions.

## Run API

```bash
uvicorn main:app --reload
```

## Swagger API Documentation

```bash
http://127.0.0.1:8000/docs
```

---

# Technologies Used
- Python
- Pandas
- NumPy
- XGBoost
- Prophet
- TensorFlow / Keras
- Statsmodels
- FastAPI
- Scikit-learn

---

# Project Structure

```bash
sales-forecasting-system/
│
├── Forecasting Case- Study.xlsx - Sheet1.csv
├── forecasting_case_study.ipynb
├── future_forecast.csv
├── xgboost_model.pkl
├── main.py
├── requirements.txt
└── README.md
```

---

# How to Run the Project

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run FastAPI Server

```bash
uvicorn main:app --reload
```

## Open Swagger Documentation

```bash
http://127.0.0.1:8000/docs
```

---

# Future Improvements
- Hyperparameter tuning
- Docker deployment
- CI/CD pipeline
- Real-time forecasting updates

---

# Author
Sairam Deshmukh
