# SmartDroneAI - AI Dispatch Simulation
# Random Forest based drone assignment

import os
import random
import math
import joblib
import pandas as pd

from simulator import (
    is_drone_eligible
)

# =========================
# Configuration
# =========================

MODEL_PATH = "models/drone_model.pkl"

NUM_DRONES = 6
NUM_INCIDENTS = 4

RANDOM_SEED = 42

random.seed(RANDOM_SEED)

FEATURES = [
    "distance",
    "battery",
    "speed",
    "wind"
]


# =========================
# Load AI Model
# =========================

model = joblib.load(MODEL_PATH)


# =========================
# Generate Drones
# =========================

def generate_ai_drones():

    drones = []

    for i in range(NUM_DRONES):

        drones.append({
            "drone_id": f"D{i + 1}",
            "x": random.uniform(0, 10),
            "y": random.uniform(0, 10),
            "battery": random.uniform(20, 100),
            "speed": random.uniform(8, 18),
            "wind": random.uniform(0, 5),
            "health": random.uniform(0.70, 1.0),
            "connection": random.uniform(0.30, 1.0),
            "available": True
        })

    return drones


# =========================
# Generate Incidents
# =========================

def generate_ai_incidents():

    incidents = []

    for i in range(NUM_INCIDENTS):

        incidents.append({
            "incident_id": f"I{i + 1}",
            "x": random.uniform(0, 10),
            "y": random.uniform(0, 10),
            "priority": random.randint(1, 5),
            "severity": random.choice([
                "low",
                "medium",
                "high"
            ])
        })

    return incidents


# =========================
# Calculate Distance
# =========================

def calculate_distance(drone, incident):

    dx = drone["x"] - incident["x"]
    dy = drone["y"] - incident["y"]

    return math.sqrt(dx ** 2 + dy ** 2)


# =========================
# AI Dispatch
# =========================

def ai_dispatch(drones, incidents):

    assignments = []

    used_drones = set()

    sorted_incidents = sorted(
        incidents,
        key=lambda item: item["priority"],
        reverse=True
    )

    for incident in sorted_incidents:

        candidates = []

        for drone in drones:

            if drone["drone_id"] in used_drones:
                continue

            if not is_drone_eligible(drone):
                continue

            distance = calculate_distance(
                drone,
                incident
            )

            input_data = pd.DataFrame(
                [[
                    distance,
                    drone["battery"],
                    drone["speed"],
                    drone["wind"]
                ]],
                columns=FEATURES
            )

            predicted_eta = model.predict(
                input_data
            )[0]

            candidates.append({
                "drone": drone,
                "distance": distance,
                "predicted_eta": float(predicted_eta)
            })

        if not candidates:

            assignments.append({
                "incident_id": incident["incident_id"],
                "priority": incident["priority"],
                "drone_id": None,
                "distance": None,
                "predicted_eta": None,
                "status": "NO AVAILABLE DRONE"
            })

            continue

        selected = min(
            candidates,
            key=lambda item: item["predicted_eta"]
        )

        drone = selected["drone"]

        used_drones.add(drone["drone_id"])

        assignments.append({
            "incident_id": incident["incident_id"],
            "priority": incident["priority"],
            "drone_id": drone["drone_id"],
            "distance": round(selected["distance"], 3),
            "predicted_eta": round(
                selected["predicted_eta"], 2
            ),
            "status": "ASSIGNED"
        })

    return assignments


# =========================
# Display Results
# =========================

def display_results(drones, incidents, assignments):

    print("\n" + "=" * 55)
    print("       SMARTDRONEAI - AI DISPATCH")
    print("=" * 55)

    print("\nAI MODEL:", type(model).__name__)

    print("\nDRONE FLEET")
    print("-" * 55)

    for drone in drones:

        status = (
            "READY"
            if is_drone_eligible(drone)
            else "UNAVAILABLE"
        )

        print(
            f"{drone['drone_id']} | "
            f"Battery: {drone['battery']:.1f}% | "
            f"Status: {status}"
        )

    print("\nAI ASSIGNMENTS")
    print("-" * 55)

    for item in assignments:

        if item["drone_id"] is None:

            print(
                f"{item['incident_id']} | "
                f"NO AVAILABLE DRONE"
            )

        else:

            print(
                f"{item['incident_id']} | "
                f"Drone: {item['drone_id']} | "
                f"Predicted ETA: "
                f"{item['predicted_eta']} seconds"
            )

    assigned = [
        item for item in assignments
        if item["status"] == "ASSIGNED"
    ]

    print("\nSUMMARY")
    print("-" * 55)

    print("Total drones:", len(drones))
    print("Total incidents:", len(incidents))
    print("Assigned incidents:", len(assigned))
    print(
        "Unassigned incidents:",
        len(incidents) - len(assigned)
    )

    if assigned:

        average_eta = sum(
            item["predicted_eta"]
            for item in assigned
        ) / len(assigned)

        print(
            "Average predicted ETA:",
            round(average_eta, 2),
            "seconds"
        )

    print("\nAI dispatch completed!")


# =========================
# Main
# =========================

def main():

    drones = generate_ai_drones()

    incidents = generate_ai_incidents()

    assignments = ai_dispatch(
        drones,
        incidents
    )

    display_results(
        drones,
        incidents,
        assignments
    )

    os.makedirs("data", exist_ok=True)

    pd.DataFrame(assignments).to_csv(
        "data/ai_assignments.csv",
        index=False
    )

    print("\nAI assignments saved successfully!")


if __name__ == "__main__":
    main()