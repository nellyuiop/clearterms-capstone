from app.models.analysis import AnalysisCategory, AgreementAnalysis


def validate_analysis(analysis: AgreementAnalysis) -> AgreementAnalysis:
    """Validate that analysis results are complete and traceable."""

    clause_ids = {clause.clause_id for clause in analysis.clauses}

    categories = [item.category for item in analysis.summary_items]

    if len(categories) != len(set(categories)):
        raise ValueError("Each analysis category must appear only once.")

    missing_categories = set(AnalysisCategory) - set(categories)

    if missing_categories:
        missing = ", ".join(category.value for category in missing_categories)
        raise ValueError(f"Missing analysis categories: {missing}")

    for item in analysis.summary_items:
        unknown_clause_ids = (
            set(item.evidence_clause_ids) - clause_ids
        )

        if unknown_clause_ids:
            unknown = ", ".join(sorted(unknown_clause_ids))
            raise ValueError(
                f"Category '{item.category.value}' references unknown "
                f"clause IDs: {unknown}"
            )

    return analysis