from app.models.analysis import AnalysisCategory


AGREEMENT_CONCEPTS = {
    AnalysisCategory.PAYMENTS: {
        "label": "Payments",
        "description": (
            "Identify prices, fees, deposits, taxes, payment dates, "
            "late-payment consequences, and refunds."
        ),
        "signals": [
            "price",
            "fee",
            "payment",
            "deposit",
            "refund",
            "late",
            "invoice",
            "interest",
        ],
    },
    AnalysisCategory.OBLIGATIONS: {
        "label": "Obligations",
        "description": (
            "Identify actions that each party must perform or avoid."
        ),
        "signals": [
            "must",
            "shall",
            "required",
            "responsible",
            "agree to",
            "prohibited",
        ],
    },
    AnalysisCategory.DEADLINES: {
        "label": "Deadlines",
        "description": (
            "Identify important dates, notice periods, response windows, "
            "and time limits."
        ),
        "signals": [
            "期限",
            "deadline",
            "within",
            "days",
            "months",
            "notice",
            "before",
            "after",
        ],
    },
    AnalysisCategory.AUTOMATIC_RENEWALS: {
        "label": "Automatic renewals",
        "description": (
            "Identify whether the agreement renews automatically and "
            "what notice is required to prevent renewal."
        ),
        "signals": [
            "renew",
            "renewal",
            "automatically",
            "subscription",
            "notice period",
            "continues",
        ],
    },
    AnalysisCategory.CANCELLATION: {
        "label": "Cancellation",
        "description": (
            "Identify how and when a party can cancel or terminate the "
            "agreement and any related consequences."
        ),
        "signals": [
            "cancel",
            "cancellation",
            "terminate",
            "termination",
            "end this agreement",
            "notice",
        ],
    },
    AnalysisCategory.DATA_USAGE: {
        "label": "Data usage",
        "description": (
            "Identify how personal or user data may be collected, used, "
            "stored, shared, or disclosed."
        ),
        "signals": [
            "personal data",
            " 개인정보",
            "privacy",
            "information",
            "collect",
            "store",
            "share",
            "第三方",
        ],
    },
    AnalysisCategory.RESTRICTIONS: {
        "label": "Important restrictions",
        "description": (
            "Identify limits on use, liability, warranties, assignments, "
            "intellectual property, or other important restrictions."
        ),
        "signals": [
            "cannot",
            "may not",
            "restriction",
            "limit",
            "liability",
            "warranty",
            "intellectual property",
            "assign",
        ],
    },
}


def get_concept(category: AnalysisCategory) -> dict:
    """Return the explanation rules for one analysis category."""
    return AGREEMENT_CONCEPTS[category]