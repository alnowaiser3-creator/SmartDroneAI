# SmartDroneAI - Model Generalization Test

import os
import numpy as np
import pandas as pd
import joblib

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# =====================================
# SETTINGS
# =====================================

MODEL_PATH = "models/drone_model.pkl"
OUTPUT_PATH = "data/generalization_test.csv"

NUM_SAMPLES = 10000
RANDOM_SEED = 2026

FEATURES = ["distance", "battery", "speed", "wind"]

# =====================================
# LOAD MODEL
# =====================================

print("=" * 55)
print("SMARTDRONEAI - GENERALIZATION TEST")
print("=" * 55)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "Trained model not found. Train the model first."
    )

model = joblib.load(MODEL_PATH)

print("\nModel loaded successfully!")

# =====================================
# GENERATE NEW TEST DATA
# =====================================

rng = np.random.default_rng(RANDOM_SEED)

distance = rng.uniform(0.5, 15.0, NUM_SAMPLES)
battery = rng.uniform(10, 100, NUM_SAMPLES)
speed = rng.uniform(8, 18, NUM_SAMPLES)
wind = rng.uniform(0, 8, NUM_SAMPLES)

# Independent simulated test conditions
effective_speed = np.maximum(3, speed - wind)

actual_eta = (
    distance * 1000 / effective_speed
)

noise = rng.normal(0, 8, NUM_SAMPLES)

actual_eta = np.maximum(
    actual_eta + noise,
    1
)

test_data = pd.DataFrame({
    "distance": distance,
    "battery": battery,
    "speed": speed,
    "wind": wind
})

# =====================================
# MODEL PREDICTIONS
# =====================================

predictions = model.predict(test_data[FEATURES])

# =====================================
# EVALUATION
# =====================================

mae = mean_absolute_error(
    actual_eta,
    predictions
)

rmse = np.sqrt(
    mean_squared_error(actual_eta, predictions)
)

r2 = r2_score(
    actual_eta,
    predictions
)

# =====================================
# SAVE RESULTS
# =====================================

results = test_data.copy()

results["actual_eta"] = actual_eta
results["predicted_eta"] = predictions

results["absolute_error"] = np.abs(
    actual_eta - predictions
)

os.makedirs("data", exist_ok=True)

results.to_csv(
    OUTPUT_PATH,
    index=False
)

# =====================================
# PRINT REPORT
# =====================================

print("\nGENERALIZATION TEST RESULTS")
print("-" * 55)

print("New test samples:", NUM_SAMPLES)

print("MAE:", round(mae, 2), "seconds")
print("RMSE:", round(rmse, 2), "seconds")
print("R2:", round(r2, 5))

print("\nERROR ANALYSIS")
print("-" * 55)

print(
    "Maximum error:",
    round(results["absolute_error"].max(), 2),
    "seconds"
)

print(
    "Median error:",
    round(results["absolute_error"].median(), 2),
    "seconds"
)

print(
    "90th percentile error:",
    round(results["absolute_error"].quantile(0.90), 2),
    "seconds"
)

print("\nResults saved to:", OUTPUT_PATH)

print("=" * 55)
print("GENERALIZATION TEST COMPLETED!")
print("=" * 55)