import pandas as pd

def split_sites():
    df = pd.read_excel("input/batch_urls.xlsx", engine="openpyxl")
    df.columns = df.columns.str.lower().str.strip()

    static_sites = df[df["type"] == "static"].to_dict("records")
    dynamic_sites = df[df["type"] == "dynamic"].to_dict("records")

    return static_sites, dynamic_sites
