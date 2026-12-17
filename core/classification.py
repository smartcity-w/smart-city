from typing import Any


VALID_DOMAINS = {"mobility", "energy", "security", "environment"}
VALID_CRITICALITIES = {"routine", "operational", "critical"}


def classify_transaction(domain: str, data: dict[str, Any]) -> str:
    """Classificateur initial à base de règles. À adapter selon les règles validées par l'équipe."""
    domain = domain.lower()
    if domain not in VALID_DOMAINS:
        raise ValueError(f"Domaine inconnu : {domain}")

    # Example rule for a pollution sensor; tune thresholds with the team.
    if domain == "environment" and data.get("pollution_index", 0) >= 150:
        return "critical"

    if data.get("alert", False):
        return "critical"

    if data.get("status") in {"warning", "maintenance"}:
        return "operational"

    return "routine"
