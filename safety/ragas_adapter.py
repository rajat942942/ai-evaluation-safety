"""Optional Ragas adapter; requires an explicitly configured evaluator."""

from safety.validation import validate_case


def evaluate(cases: list[dict[str, object]], evaluator):
    if not cases:
        raise ValueError("At least one evaluation case is required")
    for case in cases:
        validate_case(case)
    try:
        from ragas import EvaluationDataset, evaluate as ragas_evaluate
        from ragas.metrics import Faithfulness
    except ImportError as exc:
        raise RuntimeError("Install requirements-integrations.txt for Ragas") from exc
    dataset = EvaluationDataset.from_list(cases)
    return ragas_evaluate(dataset=dataset, metrics=[Faithfulness()], llm=evaluator)
