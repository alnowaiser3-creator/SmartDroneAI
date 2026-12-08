# Smart Drone Dispatch - Improved Version

import pandas as pd
import joblib

model = joblib.load("models/drone_model.pkl")

FEATURES = ["distance", "battery", "speed", "wind"]


def select_drone(
    drones,
    min_battery=30,
    min_health=0.75,
    min_connection=0.45
):

    if not drones:
        print("No drones provided")
        return None

    data = pd.DataFrame(drones)

    required_columns = FEATURES + [
        "drone_id",
        "ready",
        "health_score",
        "connection_quality",
        "mission_battery_ok"
    ]

    missing = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # Convert numerical features
    numeric_columns = FEATURES + [
        "health_score",
        "connection_quality"
    ]

    for col in numeric_columns:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    data["ready"] = data["ready"].astype(bool)
    data["mission_battery_ok"] = (
        data["mission_battery_ok"].astype(bool)
    )

    # Identify eligible drones
    data["eligible"] = (
        data[FEATURES].notna().all(axis=1)
        & (data["battery"] >= min_battery)
        & (data["health_score"] >= min_health)
        & (data["connection_quality"] >= min_connection)
        & data["ready"]
        & data["mission_battery_ok"]
    )

    # Explain rejection reasons
    def rejection_reason(row):
        reasons = []

        if not row["ready"]:
            reasons.append("Not ready")

        if pd.isna(row["battery"]) or row["battery"] < min_battery:
            reasons.append("Low battery")

        if pd.isna(row["health_score"]) or row["health_score"] < min_health:
            reasons.append("Health check failed")

        if pd.isna(row["connection_quality"]) or row["connection_quality"] < min_connection:
            reasons.append("Weak connection")

        if not row["mission_battery_ok"]:
            reasons.append("Insufficient mission battery")

        if row[FEATURES].isna().any():
            reasons.append("Missing flight data")

        return ", ".join(reasons) if reasons else "Eligible"

    data["status"] = data.apply(rejection_reason, axis=1)

    eligible = data[data["eligible"]].copy()

    print("\n===== DRONE FLEET STATUS =====")

    if eligible.empty:
        print("No safe eligible drones available")
        print(data[["drone_id", "status"]].to_string(index=False))
        return None

    # Predict ETA using Random Forest
    predictions = model.predict(eligible[FEATURES])

    eligible["predicted_eta"] = predictions

    # Sort by predicted arrival time
    ranking = eligible.sort_values("predicted_eta")

    print("\n===== DRONE RANKING =====")

    print(
        ranking[
            ["drone_id", "predicted_eta", "battery", "status"]
        ].to_string(index=False)
    )

    best_drone = ranking.iloc[0]

    print("\n===== FINAL DECISION =====")
    print("Selected Drone:", best_drone["drone_id"])
    print(
        "Predicted ETA:",
        round(best_drone["predicted_eta"], 2),
        "seconds"
    )

    return best_drone


if __name__ == "__main__":

    test_drones = [
        {
            "drone_id": "D1",
            "distance": 5.0,
            "battery": 90,
            "speed": 12,
            "wind": 2,
            "ready": True,
            "health_score": 0.95,
            "connection_quality": 0.90,
            "mission_battery_ok": True
        },
        {
            "drone_id": "D2",
            "distance": 3.0,
            "battery": 75,
            "speed": 10,
            "wind": 3,
            "ready": True,
            "health_score": 0.92,
            "connection_quality": 0.85,
            "mission_battery_ok": True
        },
        {
            "drone_id": "D3",
            "distance": 7.0,
            "battery": 20,
            "speed": 15,
            "wind": 1,
            "ready": True,
            "health_score": 0.95,
            "connection_quality": 0.90,
            "mission_battery_ok": False
        },
        {
            "drone_id": "D4",
            "distance": 4.0,
            "battery": 85,
            "speed": 14,
            "wind": 2,
            "ready": True,
            "health_score": 0.98,
            "connection_quality": 0.95,
            "mission_battery_ok": True
        }
    ]

    result = select_drone(test_drones)