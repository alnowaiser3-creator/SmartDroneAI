# SmartDroneAI - 1000 Simulation Experiments

import random
import pandas as pd
import numpy as np

from simulator import (
    generate_drones,
    generate_incidents,
    dispatch_drones
)

# Experiment settings
NUM_EXPERIMENTS = 1000

random.seed(42)
np.random.seed(42)

results = []

for experiment in range(NUM_EXPERIMENTS):

    drones = generate_drones()
    incidents = generate_incidents()

    assignments = dispatch_drones(
        drones,
        incidents
    )

    assigned = [
        item for item in assignments
        if item["status"] == "ASSIGNED"
    ]

    unassigned = [
        item for item in assignments
        if item["status"] != "ASSIGNED"
    ]

    total_incidents = len(incidents)

    assignment_rate = (
        len(assigned) / total_incidents
    ) * 100

    average_eta = (
        np.mean([item["eta"] for item in assigned])
        if assigned else np.nan
    )

    results.append({
        "experiment": experiment + 1,
        "total_incidents": total_incidents,
        "assigned_incidents": len(assigned),
        "unassigned_incidents": len(unassigned),
        "assignment_rate": assignment_rate,
        "average_eta": average_eta
    })


# Convert results to DataFrame
df = pd.DataFrame(results)

# Overall statistics
overall_assignment_rate = df["assignment_rate"].mean()
overall_eta = df["average_eta"].mean()

print("\n" + "=" * 55)
print("       SMARTDRONEAI - EXPERIMENT RESULTS")
print("=" * 55)

print("Experiments:", NUM_EXPERIMENTS)

print(
    "Average assignment rate:",
    round(overall_assignment_rate, 2),
    "%"
)

print(
    "Average ETA:",
    round(overall_eta, 2),
    "seconds"
)

print(
    "Average assigned incidents:",
    round(df["assigned_incidents"].mean(), 2)
)

print(
    "Average unassigned incidents:",
    round(df["unassigned_incidents"].mean(), 2)
)

# Save detailed results
df.to_csv(
    "data/1000_experiments.csv",
    index=False
)

print("\nDetailed results saved successfully!")
print("=" * 55)