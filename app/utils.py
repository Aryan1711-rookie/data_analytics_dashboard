import pandas as pd

def load_data(file):
    if file.name.endswith('.csv'):
        return pd.read_csv(file)
    else:
        return pd.read_excel(file)
    raise ValueError("Unsupported file format")