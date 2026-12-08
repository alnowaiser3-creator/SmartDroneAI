# Train Random Forest Model

import os
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import mean_absolute_error

# Load data
data = pd.read_csv("data/drone_data.csv")

# Select features and target
features = ["distance", "battery", "speed", "wind"]

X = data[features]
y = data["eta"]
groups = data["scenario"]

# Separate training and testing scenarios
splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.2,
    random_state=42
)

train_index, test_index = next(
    splitter.split(X, y, groups)
)

X_train = X.iloc[train_index]
X_test = X.iloc[test_index]

y_train = y.iloc[train_index]
y_test = y.iloc[test_index]

# Create model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

error = mean_absolute_error(y_test, predictions)

# Save model and test data
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/drone_model.pkl")

test_data = X_test.copy()
test_data["eta"] = y_test

test_data.to_csv("data/test_data.csv", index=False)

print("Model trained successfully!")
print("Mean Absolute Error:", error)