# SmartDroneAI - Multi-Drone / Multi-Incident Simulator

import random
import math
import pandas as pd


# =========================
# Simulation Configuration
# =========================

RANDOM_SEED = 42

NUM_DRONES = 6
NUM_INCIDENTS = 4

MIN_BATTERY = 30
MIN_CONNECTION = 0.45
MIN_HEALTH = 0.75

random.seed(RANDOM_SEED)


# =========================
# Generate Virtual Drones
# =========================

def generate_drones():

    drones = []

    for i in range(NUM_DRONES):

        drone = {
            "drone_id": f"D{i + 1}",
            "x": random.uniform(0, 20),
            "y": random.uniform(0, 20),
            "battery": random.uniform(20, 100),
            "speed": random.uniform(8, 18),
            "wind": random.uniform(0, 5),
            "health": random.uniform(0.70, 1.0),
            "connection": random.uniform(0.30, 1.0),
            "available": True
        }

        drones.append(drone)

    return drones


# =========================
# Generate Virtual Incidents
# =========================

def generate_incidents():

    incidents = []

    for i in range(NUM_INCIDENTS):

        incident = {
            "incident_id": f"I{i + 1}",
            "x": random.uniform(0, 20),
            "y": random.uniform(0, 20),
            "severity": random.choice(["low", "medium", "high"]),
            "priority": random.randint(1, 5)
        }

        incidents.append(incident)

    return incidents


# =========================
# Calculate Distance
# =========================

def calculate_distance(drone, incident):

    dx = drone["x"] - incident["x"]
    dy = drone["y"] - incident["y"]

    return math.sqrt(dx ** 2 + dy ** 2)


# =========================
# Estimate Arrival Time
# =========================

def calculate_eta(drone, incident):

    distance_km = calculate_distance(drone, incident)

    effective_speed = max(
        3,
        drone["speed"] - drone["wind"]
    )

    distance_meters = distance_km * 1000

    eta = distance_meters / effective_speed

    return eta


# =========================
# Check Drone Eligibility
# =========================

def is_drone_eligible(drone):

    if not drone["available"]:
        return False

    if drone["battery"] < MIN_BATTERY:
        return False

    if drone["health"] < MIN_HEALTH:
        return False

    if drone["connection"] < MIN_CONNECTION:
        return False

    return True


# =========================
# Dispatch Simulation
# =========================

def dispatch_drones(drones, incidents):

    assignments = []
    used_drones = set()

    # Process high-priority incidents first
    sorted_incidents = sorted(
        incidents,
        key=lambda incident: incident["priority"],
        reverse=True
    )

    for incident in sorted_incidents:

        candidates = []

        for drone in drones:

            if drone["drone_id"] in used_drones:
                continue

            if not is_drone_eligible(drone):
                continue

            eta = calculate_eta(drone, incident)

            candidates.append({
                "drone": drone,
                "eta": eta
            })

        if not candidates:

            assignments.append({
                "incident_id": incident["incident_id"],
                "priority": incident["priority"],
                "drone_id": None,
                "eta": None,
                "status": "NO AVAILABLE DRONE"
            })

            continue

        # Select the drone with the shortest estimated arrival time
        selected = min(
            candidates,
            key=lambda item: item["eta"]
        )

        drone = selected["drone"]

        used_drones.add(drone["drone_id"])

        assignments.append({
            "incident_id": incident["incident_id"],
            "priority": incident["priority"],
            "drone_id": drone["drone_id"],
            "eta": round(selected["eta"], 2),
            "status": "ASSIGNED"
        })

    return assignments


# =========================
# Display Simulation Results
# =========================

def display_results(drones, incidents, assignments):

    print("\n" + "=" * 55)
    print("       SMARTDRONEAI SIMULATION SYSTEM")
    print("=" * 55)

    print("\nVIRTUAL FLEET")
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
            f"Speed: {drone['speed']:.1f} m/s | "
            f"Status: {status}"
        )

    print("\nACTIVE INCIDENTS")
    print("-" * 55)

    for incident in incidents:

        print(
            f"{incident['incident_id']} | "
            f"Priority: {incident['priority']} | "
            f"Severity: {incident['severity']} | "
            f"Location: ({incident['x']:.2f}, "
            f"{incident['y']:.2f})"
        )

    print("\nDRONE ASSIGNMENTS")
    print("-" * 55)

    for assignment in assignments:

        if assignment["drone_id"] is None:

            print(
                f"{assignment['incident_id']} | "
                f"NO DRONE AVAILABLE"
            )

        else:

            print(
                f"{assignment['incident_id']} | "
                f"Drone: {assignment['drone_id']} | "
                f"ETA: {assignment['eta']} seconds"
            )

    assigned_count = sum(
        1 for item in assignments
        if item["status"] == "ASSIGNED"
    )

    print("\nSIMULATION SUMMARY")
    print("-" * 55)
    print("Total drones:", len(drones))
    print("Total incidents:", len(incidents))
    print("Assigned incidents:", assigned_count)
    print("Unassigned incidents:", len(incidents) - assigned_count)

    print("\nSimulation completed successfully!")
    print("=" * 55)


# =========================
# Main Program
# =========================

def main():

    drones = generate_drones()

    incidents = generate_incidents()

    assignments = dispatch_drones(
        drones,
        incidents
    )

    display_results(
        drones,
        incidents,
        assignments
    )

    # Save simulation results
    pd.DataFrame(drones).to_csv(
        "data/simulation_drones.csv",
        index=False
    )

    pd.DataFrame(incidents).to_csv(
        "data/simulation_incidents.csv",
        index=False
    )

    pd.DataFrame(assignments).to_csv(
        "data/simulation_assignments.csv",
        index=False
    )

    print("\nSimulation files saved in the data folder.")


if __name__ == "__main__":
    main()