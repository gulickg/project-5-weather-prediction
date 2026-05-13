from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
# input layer
#LSTM layer
#Dropout layer
#dense layer
#output layer

def build_model(input_shape, output_size):
    model=Sequential()
    model.add(LSTM(64, input_shape=input_shape))
    model.add(Dropout(0.2))
    model.add(Dense(32, activation="relu"))
    model.add(Dense(output_size))

    model.compile(
        optimizer='adam',
        loss='mse',
        metrics=['mae']
    )
    return model