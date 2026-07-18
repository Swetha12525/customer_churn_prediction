import streamlit as st
import joblib
import pandas as pd

model = joblib.load("customer_churn_model.pkl")

st.title("Customer churn prediction")

age = st.number_input("Enter Age", min_value=18)
balance = st.number_input("Enter Balance")
salary = st.number_input("Enter Salary")

if st.button("Predict"):
    data = pd.DataFrame({
        "age": [age],
        "balance": [balance],
        "salary": [salary]
    })

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("Customer will Churn")
    else:
        st.success("Customer will Not Churn")