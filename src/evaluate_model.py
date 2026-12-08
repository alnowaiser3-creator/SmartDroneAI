# Evaluate AI Model

import pandas as pd
import joblib

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Load testing data
data = pd.read_csv("data/test_data.csv")

features = ["distance", "battery", "speed", "wind"]

X = data[features]
y = data["eta"]

# Load trained model
model = joblib.load("models/drone_model.pkl")

# Make predictions
predictions = model.predict(X)

# Calculate evaluation metrics
print("MAE:", mean_absolute_error(y, predictions))

print(
    "RMSE:",
    mean_squared_error(y, predictions) ** 0.5
)

print("R2:", r2_score(y, predictions))