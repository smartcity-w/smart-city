def calculate_reputation(reliability: float, availability: float, history: float, certification: float) -> float:
    """Simple weighted score in [0, 1]; weights are provisional."""
    values = [reliability, availability, history, certification]
    if any(value < 0 or value > 1 for value in values):
        raise ValueError("All reputation inputs must be between 0 and 1.")
    return 0.40 * reliability + 0.20 * availability + 0.25 * history + 0.15 * certification
