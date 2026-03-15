import numpy as np
from tensorflow.keras.models import load_model

model=load_model("backend/models/transformer_model.h5",compile=False)

def predict_price(prices):

    arr=np.array(prices[-60:])

    arr=arr.reshape(1,60,1)

    pred=model.predict(arr)

    return float(pred[0][0])