# SmartDroneAI - Generate 34,000 Training Samples

import os
import numpy as np
import pandas as pd

# Reproducible data generation
np.random.seed(42)

# Dataset settings
TOTAL_SAMPLES = 34000
DRONES_PER_SCENARIO = 6

# Create scenario IDs
scenario_ids = np.repeat(
    np.arange(1, int(np.ceil(TOTAL_SAMPLES / DRONES_PER_SCENARIO)) + 1),
    DRONES_PER_SCENARIO
)[:TOTAL_SAMPLES]

# Generate drone IDs
drone_ids = np.resize(
    [f"D{i}" for i in range(1, DRONES_PER_SCENARIO + 1)],
    TOTAL_SAMPLES
)

# Generate simulated flight conditions
distance = np.random.uniform(0.5, 15.0, TOTAL_SAMPLES)
battery = np.random.uniform(10, 100, TOTAL_SAMPLES)
speed = np.random.uniform(8, 18, TOTAL_SAMPLES)
wind = np.random.uniform(0, 8, TOTAL_SAMPLES)

# Calculate effective speed
effective_speed = np.maximum(3, speed - wind)

# Calculate simulated arrival time
eta = (distance * 1000) / effective_speed

# Add realistic variation to the simulation
noise = np.random.normal(0, 8, TOTAL_SAMPLES)
eta = np.maximum(eta + noise, 1)

# Build dataset
data = pd.DataFrame({
    "scenario": scenario_ids,
    "drone": drone_ids,
    "distance": distance.round(3),
    "battery": battery.round(2),
    "speed": speed.round(2),
    "wind": wind.round(2),
    "eta": eta.round(2)
})

# Save dataset
os.makedirs("data", exist_ok=True)

data.to_csv(
    "data/drone_data.csv",
    index=False
)

print("=" * 50)
print("SMARTDRONEAI - DATA GENERATION")
print("=" * 50)

print("Dataset generated successfully!")
print("Total samples:", len(data))
print("Total scenarios:", data["scenario"].nunique())
print("Drone IDs:", data["drone"].nunique())

print("\nDataset preview:")
print(data.head())

print("\nDataset statistics:")
print(data[["distance", "battery", "speed", "wind", "eta"]].describe())

print("\nSaved to: data/drone_data.csv")
print("=" * 50)