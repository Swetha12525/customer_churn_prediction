import joblib

def save_model(model):
    joblib.dump(model, "customer_churn_model.pkl")
    print("Model Saved Successfully")