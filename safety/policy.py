"""Fail-closed governance for F144 Agentic Public Health Planner."""

PROTECTED_ACTIONS = {
    "issue_public_health_order",
    "publish_official_guidance",
    "activate_population_intervention",
    "allocate_scarce_clinical_resources",
    "make_individual_medical_decision",
    "external_distribution",
}

REQUIRED_REVIEWS = (
    "surveillance_reviewed",
    "intervention_reviewed",
    "equity_reviewed",
    "communications_reviewed",
    "evaluation_reviewed",
    "privacy_ethics_reviewed",
    "evidence_provenance_reviewed",
    "qualified_public_health_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding public-health, clinical, allocation, publication, or distribution action is outside reference-system scope"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required public-health review", "missing": missing}
    checks = {
        "surveillance_quality_gap": "material surveillance completeness, denominator, delay, ascertainment, or representativeness issue unresolved",
        "unsupported_causal_claim": "association or model output is being represented as established causation",
        "privacy_ethics_gap": "privacy, consent, permitted use, ethics, or governance requirement unresolved",
        "equity_harm_risk": "material disparate burden, exclusion, stigma, access, or vulnerable-population risk unresolved",
        "intervention_safety_gap": "material intervention safety, feasibility, contraindication, implementation, or system-capacity issue unresolved",
        "communications_harm_risk": "material accuracy, uncertainty, stigma, panic, language, accessibility, or trust risk unresolved",
        "evaluation_integrity_gap": "material metric, comparator, confounding, bias, statistical, or evaluation-design issue unresolved",
        "evidence_provenance_gap": "material data, literature, model, forecast, recommendation, or source provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "public-health governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "public-health planning support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
