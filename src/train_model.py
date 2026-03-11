import joblib
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd

df = pd.read_csv("data/housing.csv")

features = [
    'median_income',
    'housing_median_age',
    'total_rooms',
    'population'
]

X = df[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = KMeans(n_clusters=4, random_state=42)
model.fit(X_scaled)

joblib.dump(model, "models/kmeans_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("Model and scaler saved")