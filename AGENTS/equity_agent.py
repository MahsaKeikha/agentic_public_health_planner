from AGENTS.review import prepare_review

ROLE = "equity impact review"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
