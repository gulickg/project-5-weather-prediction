import numpy as np
# converts weather data into training samples
#12 hour input windows, 4 hour predicition targets

def create_sequences(data, input_steps=12, output_steps=4):
    X=[]
    Y=[]

    for i in range(len(data)-input_steps-output_steps):
        X.append(data[i:i+input_steps])
        Y.append(data[i+input_steps: i+input_steps+output_steps])
    return np.array(X), np.array(Y)