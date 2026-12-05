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
        AnalysisCategory.PAYMENTS: "les paiements",
        AnalysisCategory.OBLIGATIONS: "les obligations",
        AnalysisCategory.DEADLINES: "les délais",
        AnalysisCategory.AUTOMATIC_RENEWALS: (
            "les renouvellements automatiques"
        ),
        AnalysisCategory.CANCELLATION: "la résiliation",
        AnalysisCategory.DATA_USAGE: "l'utilisation des données",
        AnalysisCategory.RESTRICTIONS: "les restrictions importantes",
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


LOCALIZED_SIGNALS = {
    SupportedLanguage.FRENCH: {
        AnalysisCategory.PAYMENTS: [
            "payer",
            "paiement",
            "frais",
            "prix",
            "remboursement",
            "facture",
        ],
        AnalysisCategory.OBLIGATIONS: [
            "doit",
            "devra",
            "obligation",
            "responsable",
            "requis",
        ],
        AnalysisCategory.DEADLINES: [
            "délai",
            "jours",
            "mois",
            "avant",
            "après",
            "date limite",
        ],
        AnalysisCategory.AUTOMATIC_RENEWALS: [
            "renouvellement",
            "renouvelé",
            "renouvelle",
            "automatiquement",
            "abonnement",
        ],
        AnalysisCategory.CANCELLATION: [
            "résiliation",
            "résilier",
            "annuler",
            "annulation",
            "mettre fin",
        ],
        AnalysisCategory.DATA_USAGE: [
            "données",
            "confidentialité",
            "collecter",
            "partager",
            "stocker",
            "informations personnelles",
        ],
        AnalysisCategory.RESTRICTIONS: [
            "interdit",
            "ne peut pas",
            "limitation",
            "responsabilité",
            "garantie",
        ],
    },
    SupportedLanguage.ARABIC: {
        AnalysisCategory.PAYMENTS: [
            "دفع",
            "المدفوعات",
            "رسوم",
            "سعر",
            "استرداد",
            "فاتورة",
        ],
        AnalysisCategory.OBLIGATIONS: [
            "يجب",
            "يلتزم",
            "التزام",
            "مسؤول",
            "مطلوب",
        ],
        AnalysisCategory.DEADLINES: [
    "مهلة",
    "أيام",
    "يوم",
    "أشهر",
    "قبل",
    "بعد",
    "موعد",
    "خلال",
    "يوماً",
],
        AnalysisCategory.AUTOMATIC_RENEWALS: [
            "تجديد",
            "يتجدد",
            "تلقائيا",
            "تلقائيًا",
            "اشتراك",
        ],
        AnalysisCategory.CANCELLATION: [
    "إلغاء",
    "إلغائه",
    "يتم إلغاؤه",
    "يتم إلغائه",
    "إلغاء الاتفاق",
    "إنهاء",
    "ينتهي",
],
        AnalysisCategory.DATA_USAGE: [
            "البيانات",
            "الخصوصية",
            "يجمع",
            "مشاركة",
            "تخزين",
            "المعلومات الشخصية",
        ],
        AnalysisCategory.RESTRICTIONS: [
            "ممنوع",
            "لا يجوز",
            "قيود",
            "مسؤولية",
            "ضمان",
        ],
    },
}


def get_localized_signals(
    category: AnalysisCategory,
    language: SupportedLanguage,
) -> list[str]:
    return LOCALIZED_SIGNALS.get(language, {}).get(category, [])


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
                "Consultez les clauses associées pour connaître les "
                "conditions exactes."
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