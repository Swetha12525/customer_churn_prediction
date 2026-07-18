import pandas as pd
def load_data():
    data = pd.read_csv("customer_churn.csv")
    print("missing values:")
    print(data.isnull().sum())
    print("\nDuplicate Rows:",data.duplicated().sum())
    return data