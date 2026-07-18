import matplotlib.pyplot as plt
def plot_data(data):
    data["churn"].value_counts().plot(kind="pie",autopct="%1.1f%%")
    plt.title("Customer churn")
    plt.show()
    data["age"].hist()
    plt.title("age distribution")
    plt.show()