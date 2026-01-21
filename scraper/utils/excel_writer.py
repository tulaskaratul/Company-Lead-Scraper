import os
import pandas as pd

def write_excel(records, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    df = pd.DataFrame(records)
    df.to_excel(path, index=False, engine="openpyxl")
