import joblib
import numpy as np

model = joblib.load("fraud_model.pkl")

def predict_fraud(amount, transactions):

    data = np.array([[amount, transactions]])

    prediction = model.predict(data)

    if prediction[0] == -1:
        return True
    else:
        return False