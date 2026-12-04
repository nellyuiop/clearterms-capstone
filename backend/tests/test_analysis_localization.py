from app.models.analysis import (
    AnalysisCategory,
    SupportedLanguage,
)
from app.services.analysis_localization import get_localized_explanation


def test_french_explanation_is_returned():
    explanation = get_localized_explanation(
        category=AnalysisCategory.PAYMENTS,
        language=SupportedLanguage.FRENCH,
        has_evidence=True,
    )

    assert "accord" in explanation
    assert "paiements" in explanation


def test_arabic_explanation_is_returned():
    explanation = get_localized_explanation(
        category=AnalysisCategory.CANCELLATION,
        language=SupportedLanguage.ARABIC,
        has_evidence=True,
    )

    assert "الاتفاق" in explanation
    assert "الإلغاء" in explanation


def test_unclear_explanation_is_localized():
    explanation = get_localized_explanation(
        category=AnalysisCategory.PAYMENTS,
        language=SupportedLanguage.FRENCH,
        has_evidence=False,
    )

    assert "Aucune indication claire" in explanation