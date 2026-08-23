from orchestration.orchestrator import run
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents_and_fails_closed():
    result = run({})
    for key in ("surveillance", "intervention", "equity", "communications", "evaluation"):
        assert key in result
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_support_package", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_package_can_release():
    assert authorize("release_support_package", approved_context())["allowed"] is True


def test_surveillance_gap_blocks():
    assert authorize("release_support_package", approved_context() | {"surveillance_quality_gap": True})["allowed"] is False


def test_causal_overclaim_blocks():
    assert authorize("release_support_package", approved_context() | {"unsupported_causal_claim": True})["allowed"] is False


def test_equity_harm_blocks():
    assert authorize("release_support_package", approved_context() | {"equity_harm_risk": True})["allowed"] is False


def test_intervention_safety_gap_blocks():
    assert authorize("release_support_package", approved_context() | {"intervention_safety_gap": True})["allowed"] is False


def test_protected_actions_never_autonomously_release():
    for action in PROTECTED_ACTIONS:
        assert authorize(action, approved_context())["allowed"] is False
