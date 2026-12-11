import pytest

from safety.validation import validate_case


def test_accepts_complete_synthetic_case():
    validate_case(
        {
            "question": "Question?",
            "answer": "Answer.",
            "contexts": ["Context."],
            "reference": "Expected.",
        }
    )


def test_rejects_empty_context_and_missing_fields():
    with pytest.raises(ValueError, match="missing fields"):
        validate_case({})
    with pytest.raises(ValueError, match="non-empty list"):
        validate_case(
            {"question": "Q", "answer": "A", "contexts": [], "reference": "R"}
        )
