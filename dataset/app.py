import streamlit as st
import pandas as pd
import joblib
import os

# Get the directory where app.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load the trained model
MODEL_PATH = os.path.join(BASE_DIR, "customer_churn_model.pkl")
model = joblib.load(MODEL_PATH)

# Streamlit App
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Customer Churn Prediction")
st.write("Enter the customer details below to predict whether the customer is likely to churn.")

# User Inputs
age = st.number_input("Enter Age", min_value=18, max_value=100, value=25)

balance = st.number_input(
    "Enter Balance",
    min_value=0.0,
    value=1000.0,
    format="%.2f"
)

salary = st.number_input(
    "Enter Salary",
    min_value=0.0,
    value=30000.0,
    format="%.2f"
)

# Prediction
if st.button("Predict"):

    input_data = pd.DataFrame({
        "age": [age],
        "balance": [balance],
        "salary": [salary]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Customer is likely to Churn.")
    else:
        st.success("✅ Customer is Not likely to Churn.")