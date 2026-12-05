from app.models.analysis import (
    AgreementAnalysis,
    Certainty,
    Clause,
    SupportedLanguage,
    SummaryItem,
)
from app.services.analysis_concepts import AGREEMENT_CONCEPTS
from app.services.analysis_localization import (
    get_localized_explanation,
    get_localized_signals,
)
from app.services.analysis_validation import validate_analysis


def analyze_clauses(
    clauses: list[Clause],
    language: SupportedLanguage,
) -> AgreementAnalysis:
    """Create a deterministic local analysis for development and testing."""

    summary_items = []

    for category, concept in AGREEMENT_CONCEPTS.items():
        evidence_clause_ids = []

        signals = [
            *concept["signals"],
            *get_localized_signals(category, language),
        ]

        for clause in clauses:
            clause_text = clause.text.casefold()

            if any(
                signal.casefold() in clause_text
                for signal in signals
            ):
                evidence_clause_ids.append(clause.clause_id)

        has_evidence = bool(evidence_clause_ids)

        summary_items.append(
            SummaryItem(
                category=category,
                explanation=get_localized_explanation(
                    category=category,
                    language=language,
                    has_evidence=has_evidence,
                ),
                certainty=(
                    Certainty.CONFIRMED
                    if has_evidence
                    else Certainty.NOT_CLEARLY_STATED
                ),
                evidence_clause_ids=evidence_clause_ids,
            )
        )

    analysis = AgreementAnalysis(
        language=language,
        clauses=clauses,
        summary_items=summary_items,
    )

    return validate_analysis(analysis)