from app.models.analysis import (
    AgreementAnalysis,
    Certainty,
    Clause,
    SupportedLanguage,
    SummaryItem,
)
from app.services.analysis_concepts import AGREEMENT_CONCEPTS
from app.services.analysis_validation import validate_analysis


def analyze_clauses(
    clauses: list[Clause],
    language: SupportedLanguage,
) -> AgreementAnalysis:
    """Create a deterministic local analysis for development and testing."""

    summary_items = []

    for category, concept in AGREEMENT_CONCEPTS.items():
        evidence_clause_ids = []

        for clause in clauses:
            clause_text = clause.text.casefold()

            if any(
                signal.casefold() in clause_text
                for signal in concept["signals"]
            ):
                evidence_clause_ids.append(clause.clause_id)

        if evidence_clause_ids:
            explanation = (
                f"This agreement contains language related to "
                f"{concept['label'].lower()}. Review the linked clause(s) "
                f"for the exact terms and conditions."
            )
            certainty = Certainty.CONFIRMED
        else:
            explanation = (
                f"No clear statement about {concept['label'].lower()} "
                "was found in the extracted clauses."
            )
            certainty = Certainty.NOT_CLEARLY_STATED

        summary_items.append(
            SummaryItem(
                category=category,
                explanation=explanation,
                certainty=certainty,
                evidence_clause_ids=evidence_clause_ids,
            )
        )

    analysis = AgreementAnalysis(
        language=language,
        clauses=clauses,
        summary_items=summary_items,
    )

    return validate_analysis(analysis)