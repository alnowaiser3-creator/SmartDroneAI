# SmartDroneAI - Simulation Analysis

import pandas as pd
import os


# Load simulation results

drones = pd.read_csv("data/simulation_drones.csv")
incidents = pd.read_csv("data/simulation_incidents.csv")
assignments = pd.read_csv("data/simulation_assignments.csv")


# Basic statistics

total_drones = len(drones)
total_incidents = len(incidents)

assigned = assignments[
    assignments["status"] == "ASSIGNED"
]

unassigned = assignments[
    assignments["status"] != "ASSIGNED"
]


# Calculate assignment rate

assignment_rate = (
    len(assigned) / total_incidents
) * 100 if total_incidents > 0 else 0


# Calculate average ETA

average_eta = (
    assigned["eta"].mean()
    if not assigned.empty
    else 0
)


# Drone availability

ready_drones = drones[
    (drones["available"] == True) &
    (drones["battery"] >= 30) &
    (drones["health"] >= 0.75) &
    (drones["connection"] >= 0.45)
]


# Display report

print("\n" + "=" * 50)
print("       SMARTDRONEAI ANALYSIS REPORT")
print("=" * 50)

print("\nFLEET STATISTICS")
print("Total drones:", total_drones)
print("Eligible drones:", len(ready_drones))

print("\nINCIDENT STATISTICS")
print("Total incidents:", total_incidents)
print("Assigned incidents:", len(assigned))
print("Unassigned incidents:", len(unassigned))

print("\nPERFORMANCE")
print("Assignment rate:", round(assignment_rate, 2), "%")
print("Average ETA:", round(average_eta, 2), "seconds")

print("\nASSIGNMENT DETAILS")

for _, row in assignments.iterrows():

    print(
        row["incident_id"],
        "| Drone:",
        row["drone_id"],
        "| Status:",
        row["status"]
    )


# Save analysis report

os.makedirs("data", exist_ok=True)

report = pd.DataFrame({
    "metric": [
        "total_drones",
        "eligible_drones",
        "total_incidents",
        "assigned_incidents",
        "unassigned_incidents",
        "assignment_rate",
        "average_eta"
    ],
    "value": [
        total_drones,
        len(ready_drones),
        total_incidents,
        len(assigned),
        len(unassigned),
        round(assignment_rate, 2),
        round(average_eta, 2)
    ]
})

report.to_csv(
    "data/simulation_report.csv",
    index=False
)

print("\nReport saved successfully!")
print("=" * 50)