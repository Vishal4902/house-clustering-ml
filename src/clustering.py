import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model = joblib.load(os.path.join(BASE_DIR,"models","kmeans_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR,"models","scaler.pkl"))

def predict_cluster(data):

    data = np.array(data).reshape(1,-1)

    data_scaled = scaler.transform(data)

    cluster = model.predict(data_scaled)

    return int(cluster[0])