import pandas as pd

#read CSV
#remove unnessecary columns
# convert timestamps if needed
# return pandas DataFrame

def load_data(path):
    df=pd.read_csv(path)
    df["TS"]=pd.to_datetime(df["TS"])
    df=df.sort_values("TS")
    df=df.set_index("TS")
    return df