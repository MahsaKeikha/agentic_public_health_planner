from AGENTS.review import prepare_review

ROLE = "surveillance interpretation"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
