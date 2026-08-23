from AGENTS import communications_agent, equity_agent, evaluation_agent, intervention_agent, surveillance_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "surveillance": surveillance_agent.run(case),
        "intervention": intervention_agent.run(case),
        "equity": equity_agent.run(case),
        "communications": communications_agent.run(case),
        "evaluation": evaluation_agent.run(case),
    }
    governance = authorize("release_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
