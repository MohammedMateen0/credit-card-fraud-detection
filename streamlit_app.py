import streamlit as st
import requests
import joblib
import pandas as pd

model = joblib.load("models/random_forest.pkl")
scaler = joblib.load("models/scaler.pkl")
st.set_page_config(
    page_title="Fraud Detection Dashboard",
    page_icon="💳",
    layout="wide"
)

# =====================================
# SESSION STATE INIT
# =====================================

if "Time" not in st.session_state:

    st.session_state.Time = 0.0
    st.session_state.Amount = 100.0

    for i in range(1, 29):
        st.session_state[f"V{i}"] = 0.0

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.title("💳 Fraud Detection System")

    st.markdown("---")

    st.subheader("Model Information")

    st.markdown("""
    **Model:** Random Forest

    **Precision:** 96%

    **Recall:** 76%

    **ROC-AUC:** 95.7%
    """)

    st.markdown("---")

    st.subheader("Tech Stack")

    st.markdown("""
    - FastAPI
    - Streamlit
    - Scikit-Learn
    - SHAP
    - MLflow
    - Docker
    """)

    st.markdown("---")

    st.info(
        "Predict whether a credit card transaction is fraudulent."
    )

# =====================================
# HEADER
# =====================================

st.title("💳 Credit Card Fraud Detection Dashboard")

st.write(
    "Analyze transaction data and identify potentially fraudulent activities."
)

st.divider()

# =====================================
# SAMPLE TRANSACTIONS
# =====================================

fraud_sample = {
    'Time': 18690.0,
    'V1': -15.3988450085358,
    'V2': 7.47232389650112,
    'V3': -19.0269123426632,
    'V4': 11.165525840514,
    'V5': -6.89385628014845,
    'V6': -2.12093657486019,
    'V7': -14.9133299850456,
    'V8': -0.721214094320184,
    'V9': -7.1750966153358,
    'V10': -14.166794659606,
    'V11': 10.2777688628065,
    'V12': -14.9854337328686,
    'V13': 0.345179234077653,
    'V14': -14.6663889726541,
    'V15': -0.346352541965346,
    'V16': -8.33324249555463,
    'V17': -12.6025964553952,
    'V18': -4.87668342078337,
    'V19': 0.604625910708604,
    'V20': 1.11150221461014,
    'V21': -2.44488368228,
    'V22': 0.727495341024629,
    'V23': -0.345078151264077,
    'V24': -0.981748551471828,
    'V25': 0.995271346300177,
    'V26': 0.816761717958274,
    'V27': 2.26294237384391,
    'V28': -1.17806316323334,
    'Amount': 1.0
}

# =====================================
# DEMO BUTTONS
# =====================================

st.subheader("Quick Demo")

c1, c2 = st.columns(2)

with c1:

    if st.button("🚨 Load Fraud Transaction"):

        for k, v in fraud_sample.items():
            st.session_state[k] = v

        st.rerun()

with c2:

    if st.button("🔄 Reset Inputs"):

        st.session_state.Time = 0.0
        st.session_state.Amount = 100.0

        for i in range(1, 29):
            st.session_state[f"V{i}"] = 0.0

        st.rerun()

# =====================================
# INPUTS
# =====================================

st.subheader("Transaction Details")

col1, col2, col3 = st.columns(3)

with col1:

    st.number_input("Time", key="Time")

    for i in range(1, 10):

        st.number_input(
            f"V{i}",
            key=f"V{i}",
            format="%.6f"
        )

with col2:

    for i in range(10, 20):

        st.number_input(
            f"V{i}",
            key=f"V{i}",
            format="%.6f"
        )

with col3:

    for i in range(20, 29):

        st.number_input(
            f"V{i}",
            key=f"V{i}",
            format="%.6f"
        )

    st.number_input(
        "Amount",
        key="Amount"
    )

st.divider()

# =====================================
# PREDICTION
# =====================================

if st.button(
    "🔍 Predict Fraud Risk",
    use_container_width=True
):

    payload = {
        "Time": st.session_state.Time,
        "Amount": st.session_state.Amount
    }

    for i in range(1, 29):
        payload[f"V{i}"] = st.session_state[f"V{i}"]

    try:

        response = requests.post(
            "http://localhost:8000/predict",
            json=payload,
            timeout=10
        )

        if response.status_code != 200:

            st.error(
                f"API Error: {response.text}"
            )

            st.stop()

        result = response.json()

        prob = float(
            result["fraud_probability"]
        )

        prediction = int(
            result["prediction"]
        )

        st.subheader("Prediction Results")

        m1, m2, m3 = st.columns(3)

        m1.metric(
            "Fraud Probability",
            f"{prob:.2%}"
        )

        m2.metric(
            "Threshold",
            "50%"
        )

        m3.metric(
            "Prediction",
            "Fraud" if prediction else "Legitimate"
        )

        st.progress(prob)

        if prediction == 1:

            st.error(
                f"🚨 Fraud Detected | Probability: {prob:.2%}"
            )

        else:

            st.success(
                f"✅ Legitimate Transaction | Probability: {prob:.2%}"
            )

    except Exception as e:

        st.error(
            f"Connection Error: {str(e)}"
        )

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "End-to-End Fraud Detection System | Random Forest + FastAPI + Streamlit + SHAP + MLflow"
)