import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from transformer_model import TransformerBlock
from services.crypto_api import get_prices
import tensorflow as tf

def train_model():

    prices=get_prices()

    data=np.array(prices)

    X=[]
    y=[]

    for i in range(60,len(data)):

        X.append(data[i-60:i])
        y.append(data[i])

    X=np.array(X)
    y=np.array(y)

    X=X.reshape(X.shape[0],X.shape[1],1)

    model=Sequential()

    model.add(TransformerBlock(32,2,32))
    model.add(Dense(1))

    model.compile(optimizer="adam",loss="mse")

    model.fit(X,y,epochs=10)

    model.save("../models/transformer_model.h5")

    print("Model trained")