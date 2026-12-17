from core.interfaces import ConsensusResult


def select_application_policy(criticality: str, reputation: float = 0.5) -> ConsensusResult:
    """Démonstration d'une politique applicative ; ce n'est pas le consensus natif des blocs de Besu."""
    if criticality == "routine":
        strategy, required = "weighted_round_robin", 1
    elif criticality == "operational":
        strategy, required = "proof_of_authority_approval", 2
    elif criticality == "critical":
        strategy, required = "lightweight_bft_approval", 3
    else:
        raise ValueError(f"Unknown criticality: {criticality}")

    if reputation < 0.2:
        return ConsensusResult(
            accepted=False,
            strategy=strategy,
            reason="La réputation de l'acteur est inférieure au seuil minimal.",
            approvals=0,
            required_approvals=required,
        )

    return ConsensusResult(
        accepted=True,
        strategy=strategy,
        reason="La politique applicative est satisfaite. Besu doit encore inclure la transaction dans un bloc.",
        approvals=required,
        required_approvals=required,
    )
