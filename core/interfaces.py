from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Optional


@dataclass
class Transaction:
    tx_id: str
    sender: str
    domain: str
    data: dict[str, Any]
    criticality: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    signature: Optional[str] = None


@dataclass
class Node:
    node_id: str
    node_type: str
    domain: str
    reputation: float = 0.5
    is_active: bool = True
    is_validator: bool = False


@dataclass
class ConsensusResult:
    accepted: bool
    strategy: str
    reason: str
    approvals: int = 0
    required_approvals: int = 0
