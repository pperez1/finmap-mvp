import pandas as pd

def extract_columns(file_path):
    df = pd.read_excel(file_path)
    return list(df.columns), df