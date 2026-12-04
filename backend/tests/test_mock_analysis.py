from app.models.analysis import Clause, SupportedLanguage
from app.services.mock_analysis import analyze_clauses


def test_mock_analyzer_returns_all_categories():
    clauses = [
        Clause(
            clause_id="CL-001",
            order=0,
            text="The customer must pay a monthly fee of 50 USD.",
        ),
        Clause(
            clause_id="CL-002",
            order=1,
            text=(
                "This agreement automatically renews unless cancelled "
                "within 30 days."
            ),
        ),
    ]

    result = analyze_clauses(clauses, SupportedLanguage.ENGLISH)

    assert result.language == SupportedLanguage.ENGLISH
    assert len(result.summary_items) == 7
    assert len(result.clauses) == 2


def test_mock_analyzer_links_matching_clause_as_evidence():
    clauses = [
        Clause(
            clause_id="CL-001",
            order=0,
            text="The customer must pay a monthly fee of 50 USD.",
        ),
    ]

    result = analyze_clauses(clauses, SupportedLanguage.ENGLISH)

    payments_item = next(
        item for item in result.summary_items
        if item.category.value == "payments"
    )

    assert payments_item.evidence_clause_ids == ["CL-001"]
    assert payments_item.certainty.value == "confirmed"


def test_mock_analyzer_marks_missing_information_unclear():
    clauses = [
        Clause(
            clause_id="CL-001",
            order=0,
            text="This agreement describes the service.",
        ),
    ]

    result = analyze_clauses(clauses, SupportedLanguage.ENGLISH)

    renewals_item = next(
        item for item in result.summary_items
        if item.category.value == "automatic_renewals"
    )

    assert renewals_item.evidence_clause_ids == []
    assert renewals_item.certainty.value == "not_clearly_stated"