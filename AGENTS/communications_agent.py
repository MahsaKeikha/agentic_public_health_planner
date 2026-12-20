from AGENTS.review import prepare_review

ROLE = "public health communications"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
