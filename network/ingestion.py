from datetime import datetime, timezone


def validate_sensor_payload(payload: dict) -> None:
    required = {"sensor_id", "domain", "data", "timestamp"}
    missing = required - payload.keys()
    if missing:
        raise ValueError(f"Missing fields: {sorted(missing)}")

    timestamp = datetime.fromisoformat(payload["timestamp"].replace("Z", "+00:00"))
    age_seconds = (datetime.now(timezone.utc) - timestamp).total_seconds()
    if age_seconds < -60:
        raise ValueError("Sensor timestamp is in the future.")
    if age_seconds > 300:
        raise ValueError("Sensor data is too old (maximum age: 300 seconds).")
