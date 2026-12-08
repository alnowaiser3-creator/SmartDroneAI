# SmartDroneAI - Experiment Visualization

import pandas as pd
import matplotlib.pyplot as plt
import os

# Load experiment results
data = pd.read_csv("data/1000_experiments.csv")

# Create output folder
os.makedirs("data/graphs", exist_ok=True)

# 1. Assignment Rate Distribution
plt.figure(figsize=(10, 5))

plt.hist(
    data["assignment_rate"],
    bins=15,
    edgecolor="black"
)

plt.title("Drone Assignment Rate Distribution")
plt.xlabel("Assignment Rate (%)")
plt.ylabel("Number of Experiments")
plt.grid(axis="y", alpha=0.3)

plt.savefig("data/graphs/assignment_rate.png")
plt.close()


# 2. Average ETA Distribution
eta_data = data["average_eta"].dropna()

plt.figure(figsize=(10, 5))

plt.hist(
    eta_data,
    bins=20,
    edgecolor="black"
)

plt.title("Average ETA Distribution")
plt.xlabel("ETA (Seconds)")
plt.ylabel("Number of Experiments")
plt.grid(axis="y", alpha=0.3)

plt.savefig("data/graphs/average_eta.png")
plt.close()


# 3. Assigned vs Unassigned Incidents
summary = [
    data["assigned_incidents"].mean(),
    data["unassigned_incidents"].mean()
]

plt.figure(figsize=(8, 5))

plt.bar(
    ["Assigned", "Unassigned"],
    summary,
    edgecolor="black"
)

plt.title("Average Incident Assignment")
plt.ylabel("Number of Incidents")
plt.grid(axis="y", alpha=0.3)

plt.savefig("data/graphs/incident_assignment.png")
plt.close()


print("All graphs generated successfully!")
print("Saved in data/graphs/")