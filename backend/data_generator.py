import pandas as pd
import numpy as np

def generate_data(n=1000):
    data = []
    
    for _ in range(n):
        voltage = np.random.normal(400, 5)
        frequency = np.random.normal(50, 0.2)
        temperature = np.random.normal(60, 10)
        load = np.random.normal(800, 100)

        if temperature > 80 or load > 950:
            status = "Critical"
        elif temperature > 70 or load > 850:
            status = "Warning"
        else:
            status = "Normal"

        data.append([voltage, frequency, temperature, load, status])

    df = pd.DataFrame(data, columns=[
        "voltage", "frequency", "temperature", "load", "status"
    ])
    
    df.to_csv("substation_data.csv", index=False)
    print("Dataset created!")

generate_data()