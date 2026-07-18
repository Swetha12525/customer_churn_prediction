import pandas as pd
def predict_customer(model):
    new_data=pd.DataFrame({
        "age":[30],
        "balance":[250000],
        "salary":[40000]
    })
    prediction=model.predict(new_data)
    if prediction[0]==1:
        print("Customer will churn")
    else:
        print("Customer will not churn")    