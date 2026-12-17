from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.web3_client import get_blockchain_status
from core.classification import classify_transaction
from consensus.adaptive import select_application_policy

app = FastAPI(
    title="Smart City Adaptive Blockchain API",
    version="0.1.0",
    description="API initiale pour les événements des capteurs urbains et la connexion à Besu.",
)


class SensorEvent(BaseModel):
    sensor_id: str
    domain: str
    data: dict
    reputation: float = Field(default=0.8, ge=0, le=1)


@app.get("/")
def root():
    return {"message": "L'API Smart City fonctionne", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/blockchain/status")
def blockchain_status():
    try:
        return get_blockchain_status()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Erreur de connexion à Besu : {exc}")


@app.post("/sensor-events/evaluate")
def evaluate_sensor_event(event: SensorEvent):
    try:
        criticality = classify_transaction(event.domain, event.data)
        policy = select_application_policy(criticality, event.reputation)
        return {
            "sensor_id": event.sensor_id,
            "domain": event.domain,
            "criticality": criticality,
            "application_policy": {
                "accepted": policy.accepted,
                "strategy": policy.strategy,
                "reason": policy.reason,
                "required_approvals": policy.required_approvals,
            },
            "note": "Ce point d'accès évalue l'événement ; il ne transmet pas encore de transaction à Besu.",
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
