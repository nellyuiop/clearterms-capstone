from app.models.analysis import AnalysisCategory, SupportedLanguage


CATEGORY_LABELS = {
    SupportedLanguage.ENGLISH: {
        AnalysisCategory.PAYMENTS: "payments",
        AnalysisCategory.OBLIGATIONS: "obligations",
        AnalysisCategory.DEADLINES: "deadlines",
        AnalysisCategory.AUTOMATIC_RENEWALS: "automatic renewals",
        AnalysisCategory.CANCELLATION: "cancellation",
        AnalysisCategory.DATA_USAGE: "data usage",
        AnalysisCategory.RESTRICTIONS: "important restrictions",
    },
    SupportedLanguage.FRENCH: {
        AnalysisCategory.PAYMENTS: "paiements",
        AnalysisCategory.OBLIGATIONS: "obligations",
        AnalysisCategory.DEADLINES: "délais",
        AnalysisCategory.AUTOMATIC_RENEWALS: "renouvellements automatiques",
        AnalysisCategory.CANCELLATION: "résiliation",
        AnalysisCategory.DATA_USAGE: "utilisation des données",
        AnalysisCategory.RESTRICTIONS: "restrictions importantes",
    },
    SupportedLanguage.ARABIC: {
        AnalysisCategory.PAYMENTS: "المدفوعات",
        AnalysisCategory.OBLIGATIONS: "الالتزامات",
        AnalysisCategory.DEADLINES: "المواعيد النهائية",
        AnalysisCategory.AUTOMATIC_RENEWALS: "التجديد التلقائي",
        AnalysisCategory.CANCELLATION: "الإلغاء",
        AnalysisCategory.DATA_USAGE: "استخدام البيانات",
        AnalysisCategory.RESTRICTIONS: "القيود المهمة",
    },
}


def get_localized_explanation(
    category: AnalysisCategory,
    language: SupportedLanguage,
    has_evidence: bool,
) -> str:
    label = CATEGORY_LABELS[language][category]

    if language == SupportedLanguage.FRENCH:
        if has_evidence:
            return (
                f"Cet accord contient des informations liées à {label}. "
                "Consultez la ou les clauses associées pour les conditions exactes."
            )

        return (
            f"Aucune indication claire concernant {label} "
            "n'a été trouvée dans les clauses extraites."
        )

    if language == SupportedLanguage.ARABIC:
        if has_evidence:
            return (
                f"يتضمن هذا الاتفاق معلومات تتعلق بـ{label}. "
                "راجع البنود المرتبطة للاطلاع على الشروط الدقيقة."
            )

        return (
            f"لم يتم العثور على بيان واضح بشأن {label} "
            "في البنود المستخرجة."
        )

    if has_evidence:
        return (
            f"This agreement contains language related to {label}. "
            "Review the linked clause(s) for the exact terms and conditions."
        )

    return (
        f"No clear statement about {label} "
        "was found in the extracted clauses."
    )