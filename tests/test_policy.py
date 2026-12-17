from consensus.adaptive import select_application_policy
from core.classification import classify_transaction


def test_critical_environment_event():
    assert classify_transaction("environment", {"pollution_index": 180}) == "critical"


def test_routine_event_uses_round_robin_policy():
    result = select_application_policy("routine", 0.8)
    assert result.accepted is True
    assert result.strategy == "weighted_round_robin"


def test_low_reputation_is_rejected():
    result = select_application_policy("critical", 0.1)
    assert result.accepted is False
