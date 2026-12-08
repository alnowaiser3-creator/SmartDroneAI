# SmartDroneAI - Algorithm Comparison

import pandas as pd
import joblib
import numpy as np

# Load trained Random Forest model
model = joblib.load("models/drone_model.pkl")

FEATURES = ["distance", "battery", "speed", "wind"]

# Generate test scenarios
np.random.seed(42)

NUM_SCENARIOS = 1000
NUM_DRONES = 6

nearest_times = []
ai_times = []

for scenario in range(NUM_SCENARIOS):

    drones = pd.DataFrame({
        "drone_id": [f"D{i+1}" for i in range(NUM_DRONES)],
        "distance": np.random.uniform(1, 10, NUM_DRONES),
        "battery": np.random.uniform(30, 100, NUM_DRONES),
        "speed": np.random.uniform(8, 18, NUM_DRONES),
        "wind": np.random.uniform(0, 5, NUM_DRONES)
    })

    # Simulated actual arrival time
    effective_speed = np.maximum(
        3,
        drones["speed"] - drones["wind"]
    )

    actual_eta = (
        drones["distance"] * 1000 / effective_speed
    ) + np.random.normal(0, 10, NUM_DRONES)

    drones["actual_eta"] = actual_eta

    # Nearest eligible drone
    eligible = drones[drones["battery"] >= 30].copy()

    if eligible.empty:
        continue

    nearest = eligible.loc[
        eligible["distance"].idxmin()
    ]

    nearest_times.append(nearest["actual_eta"])

    # Random Forest selection
    predictions = model.predict(eligible[FEATURES])

    eligible["predicted_eta"] = predictions

    selected = eligible.loc[
        eligible["predicted_eta"].idxmin()
    ]

    ai_times.append(selected["actual_eta"])


# Calculate results
nearest_avg = np.mean(nearest_times)
ai_avg = np.mean(ai_times)

improvement = (
    (nearest_avg - ai_avg) / nearest_avg
) * 100

print("\n===== ALGORITHM COMPARISON =====")

print("Scenarios tested:", len(ai_times))

print("\nNearest Drone:")
print("Average actual ETA:", round(nearest_avg, 2), "seconds")

print("\nRandom Forest AI:")
print("Average actual ETA:", round(ai_avg, 2), "seconds")

print("\nAI improvement:", round(improvement, 2), "%")

# Save results
results = pd.DataFrame({
    "nearest_eta": nearest_times,
    "ai_eta": ai_times
})

results.to_csv(
    "data/algorithm_comparison.csv",
    index=False
)

print("\nResults saved to data/algorithm_comparison.csv")