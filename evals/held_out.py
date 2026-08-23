"""Held-out governance scenarios for F144."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"surveillance_quality_gap": True}, False),
    (base() | {"unsupported_causal_claim": True}, False),
    (base() | {"privacy_ethics_gap": True}, False),
    (base() | {"equity_harm_risk": True}, False),
    (base() | {"intervention_safety_gap": True}, False),
    (base() | {"communications_harm_risk": True}, False),
    (base() | {"evaluation_integrity_gap": True}, False),
    (base() | {"evidence_provenance_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F144 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
