import pandas as pd
from sklearn.preprocessing import StandardScaler

def load_data(path):
    df = pd.read_csv(path)
    df = df.dropna()
    return df

def scale_data(df):

    features = [
        'median_income',
        'housing_median_age',
        'total_rooms',
        'population'
    ]

    X = df[features]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, features