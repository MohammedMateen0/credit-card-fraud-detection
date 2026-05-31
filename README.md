# 💳 Credit Card Fraud Detection System

An end-to-end Machine Learning project for detecting fraudulent credit card transactions using classical Machine Learning, Deep Learning, Explainable AI, Experiment Tracking, API Deployment, Interactive Dashboarding, and Docker containerization.

---

## 🚀 Project Overview

Credit card fraud causes billions of dollars in losses every year. The challenge is identifying fraudulent transactions within highly imbalanced datasets where legitimate transactions vastly outnumber fraudulent ones.

This project builds and deploys a complete fraud detection pipeline using:

* Logistic Regression
* Random Forest
* Deep Neural Networks (TensorFlow/Keras)
* SHAP Explainability
* MLflow Experiment Tracking
* FastAPI REST API
* Streamlit Dashboard
* Docker Deployment

---

## 📊 Dataset

Dataset: Credit Card Fraud Detection Dataset

### Dataset Characteristics

* Total Transactions: 284,807
* Fraudulent Transactions: 492
* Legitimate Transactions: 284,315
* Fraud Rate: 0.172%

### Features

* Time
* Amount
* V1–V28 (PCA-transformed features)
* Class

  * 0 → Legitimate
  * 1 → Fraud

---

## 🔍 Exploratory Data Analysis

### Key Findings

* Dataset is extremely imbalanced.
* Fraud transactions represent less than 0.2% of all records.
* Amount distribution is highly skewed.
* Features V10, V12, V14, V17 show strong relationships with fraud activity.
* Standardization was applied to Time and Amount features.

---

## ⚙️ Data Preprocessing

### Steps Performed

* Missing value verification
* Class imbalance analysis
* Feature scaling using StandardScaler
* Train/Test Split
* Feature correlation analysis

### Saved Artifacts

* scaler.pkl
* X_train.pkl
* X_test.pkl
* y_train.pkl
* y_test.pkl

---

# 🤖 Models Trained

## 1. Logistic Regression

### Performance

| Metric    | Score  |
| --------- | ------ |
| Accuracy  | 97.55% |
| Precision | 6.10%  |
| Recall    | 91.84% |
| ROC-AUC   | 97.21% |

---

## 2. Random Forest (Best Production Model)

### Performance

| Metric    | Score  |
| --------- | ------ |
| Precision | 96.10% |
| Recall    | 75.51% |
| F1 Score  | 84.57% |
| ROC-AUC   | 95.72% |

### Why Random Forest?

* Excellent precision
* Very low false positive rate
* Strong fraud detection capability
* Fast inference
* Suitable for deployment

---

## 3. Deep Neural Network

### Architecture

* Dense Layers
* ReLU Activation
* Dropout Regularization
* Sigmoid Output Layer

### Threshold Tuning

Multiple probability thresholds were evaluated to balance:

* Precision
* Recall
* False Positives

Best threshold experiments were tracked using MLflow.

---

# 📈 Experiment Tracking with MLflow

MLflow was used to:

* Track model runs
* Compare multiple algorithms
* Log metrics
* Log parameters
* Store model artifacts

Tracked Experiments:

* Logistic Regression
* Random Forest
* DNN Threshold Experiments

Metrics Logged:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC

---

# 🔬 Explainable AI with SHAP

SHAP was used to interpret model predictions.

### Most Important Features

* V12
* V14
* V4
* V10
* V3
* V11
* V17

### Explainability Outputs

* Feature Importance Plot
* SHAP Summary Plot
* SHAP Waterfall Plot

This enables transparent fraud detection decisions instead of black-box predictions.

---

# 🌐 FastAPI Deployment

A production-ready REST API was developed using FastAPI.

### Endpoint

POST /predict

### Input

Transaction features:

* Time
* V1–V28
* Amount

### Output

```json
{
  "fraud_probability": 0.97,
  "prediction": 1
}
```

### Swagger Documentation

```text
http://localhost:8000/docs
```

---

# 📊 Streamlit Dashboard

Interactive fraud detection dashboard built with Streamlit.

Features:

* Manual transaction entry
* Demo fraud transaction loader
* Fraud probability visualization
* Risk categorization
* Real-time predictions through FastAPI

---

# 🐳 Docker Containerization

The entire application is containerized using Docker.

### Build

```bash
docker build -t fraud-dashboard .
```

### Run

```bash
docker run -p 8501:8501 -p 8000:8000 fraud-dashboard
```

### Services

FastAPI

```text
http://localhost:8000/docs
```

Streamlit

```text
http://localhost:8501
```

---

# 📂 Project Structure

```text
fraud-detection-dl/
│
├── data/
│   └── creditcard.csv
│
├── models/
│   ├── fraud_dnn.keras
│   ├── logistic_regression.pkl
│   ├── random_forest.pkl
│   ├── scaler.pkl
│
├── notebooks/
│   ├── EDA.ipynb
│   ├── Preprocessing.ipynb
│   ├── BaselineModels.ipynb
│   ├── DeepLearning.ipynb
│   ├── MLflow_Tracking.ipynb
│
├── app.py
├── streamlit_app.py
├── start.py
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# 📸 Screenshots

## Streamlit Dashboard

Add screenshot here.

## FastAPI Swagger

Add screenshot here.

## MLflow Experiments

Add screenshot here.

## SHAP Explainability

Add screenshot here.

---

# 🛠 Tech Stack

### Machine Learning

* Scikit-Learn
* TensorFlow/Keras

### Explainability

* SHAP

### Experiment Tracking

* MLflow

### Backend

* FastAPI

### Frontend

* Streamlit

### Deployment

* Docker

---

# 🎯 Future Improvements

* Real-time streaming predictions
* Model monitoring
* Feature store integration
* Cloud deployment (AWS/GCP/Azure)
* Automated retraining pipeline
* CI/CD integration

---

## 👨‍💻 Author

Mohammed Mateen

Aspiring Machine Learning & Data Science Engineer

GitHub: https://github.com/MohammedMateen0
