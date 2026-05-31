import joblib
import pandas as pd

model = joblib.load("model.pkl")

def predict_fault(voltage, frequency, temperature, load):
    data = pd.DataFrame([[voltage, frequency, temperature, load]],
                        columns=["voltage", "frequency", "temperature", "load"])
    
    prediction = model.predict(data)[0]
    return prediction