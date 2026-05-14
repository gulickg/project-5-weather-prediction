from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.create_sequences import create_sequences
from src.model import build_model
# 1. load data
#2. preprocess data
#3. create sequences
#4. train/test split
#5. build model
#6. train model
#7. evaluate model

CSV_PATH= "data/raw/Project 5 Mesonet Dataset.csv"

df=load_data(CSV_PATH)
scaled_data, scaler, hourly_df= preprocess_data(df)

X, Y= create_sequences(scaled_data, input_steps=12, output_steps=4)

print("X shape: ", X.shape)
print("Y shape: ", Y.shape)