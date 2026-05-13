import pandas as pd

#read CSV
#remove unnessecary columns
# convert timestamps if needed
# return pandas DataFrame

def load_data(path):
    df=pd.read_csv(path)
    return df