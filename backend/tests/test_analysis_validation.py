import pytest

from app.models.analysis import (
    AnalysisCategory,
    AgreementAnalysis,
    Certainty,
    Clause,
    SupportedLanguage,
    SummaryItem,
)
from app.services.analysis_validation import validate_analysis


def make_analysis() -> AgreementAnalysis:
    clause = Clause(
        clause_id="CL-001",
        order=0,
        text="The customer must pay the monthly fee.",
    )

    summary_items = [
        SummaryItem(
            category=category,
            explanation=f"Information about {category.value}.",
            certainty=Certainty.CONFIRMED,
            evidence_clause_ids=["CL-001"],
        )
        for category in AnalysisCategory
    ]

    return AgreementAnalysis(
        language=SupportedLanguage.ENGLISH,
        clauses=[clause],
        summary_items=summary_items,
    )


def test_valid_analysis_passes_validation():
    analysis = make_analysis()

    result = validate_analysis(analysis)

    assert result == analysis


def test_missing_category_is_rejected():
    analysis = make_analysis()
    analysis.summary_items.pop()

    with pytest.raises(ValueError, match="Missing analysis categories"):
        validate_analysis(analysis)


def test_unknown_evidence_clause_is_rejected():
    analysis = make_analysis()
    analysis.summary_items[0].evidence_clause_ids = ["CL-999"]

    with pytest.raises(ValueError, match="unknown clause IDs"):
        validate_analysis(analysis)


def test_duplicate_category_is_rejected():
    analysis = make_analysis()
    analysis.summary_items[1].category = analysis.summary_items[0].category

    with pytest.raises(ValueError, match="only once"):
        validate_analysis(analysis)