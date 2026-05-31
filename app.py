from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np
import joblib

app = FastAPI(
    title="Fraud Detection API",
    version="1.0"
)

model = joblib.load("models/random_forest.pkl")
scaler = joblib.load("models/scaler.pkl")


class Transaction(BaseModel):
    Time: float
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: float


@app.get("/")
def home():
    return {
        "message": "Fraud Detection API Running"
    }


@app.post("/predict")
def predict(transaction: Transaction):
    columns = [
        "Time","V1","V2","V3","V4","V5","V6","V7",
        "V8","V9","V10","V11","V12","V13","V14",
        "V15","V16","V17","V18","V19","V20","V21",
        "V22","V23","V24","V25","V26","V27","V28",
        "Amount"
]

    data = pd.DataFrame(
        [[
            transaction.Time,
            transaction.V1,
            transaction.V2,
            transaction.V3,
            transaction.V4,
            transaction.V5,
            transaction.V6,
            transaction.V7,
            transaction.V8,
            transaction.V9,
            transaction.V10,
            transaction.V11,
            transaction.V12,
            transaction.V13,
            transaction.V14,
            transaction.V15,
            transaction.V16,
            transaction.V17,
            transaction.V18,
            transaction.V19,
            transaction.V20,
            transaction.V21,
            transaction.V22,
            transaction.V23,
            transaction.V24,
            transaction.V25,
            transaction.V26,
            transaction.V27,
            transaction.V28,
            transaction.Amount
    ]],
        columns=columns
)

    data_scaled = scaler.transform(data)
    print("INPUT")
    print(data)

    print("PROBABILITY")
    print(model.predict_proba(data_scaled))
    probability = model.predict_proba(
        data_scaled
    )[0][1]
    

    prediction = int(
        probability > 0.5
    )

    return {
        "fraud_probability": float(probability),
        "prediction": prediction
    }