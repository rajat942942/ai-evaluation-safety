"""Optional DeepEval relevance check; evaluator/model is supplied by the caller."""


def evaluate(question: str, answer: str, evaluator):
    if not question.strip() or not answer.strip():
        raise ValueError("question and answer must not be empty")
    try:
        from deepeval.metrics import AnswerRelevancyMetric
        from deepeval.test_case import LLMTestCase
    except ImportError as exc:
        raise RuntimeError("Install requirements-integrations.txt for DeepEval") from exc
    metric = AnswerRelevancyMetric(model=evaluator, include_reason=True)
    metric.measure(LLMTestCase(input=question, actual_output=answer))
    return {"score": metric.score, "reason": metric.reason}
