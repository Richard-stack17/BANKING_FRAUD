import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import numpy as np

# crear datos falsos de entrenamiento
data = pd.DataFrame({
    "amount": np.random.normal(500,200,1000),
    "transactions_per_day": np.random.normal(5,2,1000)
})

model = IsolationForest(contamination=0.02)

model.fit(data)

joblib.dump(model,"fraud_model.pkl")

print("modelo entrenado")