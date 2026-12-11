"""Provider-independent checks for evaluation example records."""


def validate_case(case: dict[str, object]) -> None:
    required = {"question", "answer", "contexts", "reference"}
    missing = required.difference(case)
    if missing:
        raise ValueError(f"Evaluation case missing fields: {sorted(missing)}")
    if not isinstance(case["contexts"], list) or not case["contexts"]:
        raise ValueError("contexts must be a non-empty list")
    for key in ("question", "answer", "reference"):
        if not isinstance(case[key], str) or not case[key].strip():
            raise ValueError(f"{key} must be a non-empty string")
