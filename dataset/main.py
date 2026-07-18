from preprocess import load_data
from train_model import train_model
from evaluate import evaluate
from visualization import plot_data
from predict import predict_customer
from save_model import save_model

data = load_data()

plot_data(data)

model, X_test, y_test = train_model(data)

evaluate(model, X_test, y_test)

save_model(model)

predict_customer(model)