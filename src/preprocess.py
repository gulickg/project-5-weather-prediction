from sklearn.preprocessing import MinMaxScaler
from data_loader import load_data
#clean and normalize weather data:
#handle missing values
#select useful features
#normalize values using MinMaxScaler (scaled between 0 and 1)

# useful features:
# Temperature
# Humidity
# Pressure
# Wind Speed
# Dew Point
# Solar Radiation
# Rainfall

TARGETS= ["AirT_2m", "RH_2m", "Pressure_1", "WndSpd_2m", ""]

weather_path="data/raw/Project 5 Mesonet Dataset.csv"

def preprocess_data():
    data=load_data(weather_path)

    scaler=MinMaxScaler()
    scaled_data=scaler.fit_transform(data)
    return scaled_data