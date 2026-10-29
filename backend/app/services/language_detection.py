from langdetect import DetectorFactory, LangDetectException, detect

from app.models.analysis import SupportedLanguage


DetectorFactory.seed = 0

SUPPORTED_LANGUAGE_CODES = {
    "en": SupportedLanguage.ENGLISH,
    "fr": SupportedLanguage.FRENCH,
    "ar": SupportedLanguage.ARABIC,
}


class UnsupportedLanguageError(ValueError):
    pass


def detect_supported_language(text: str) -> SupportedLanguage:
    try:
        detected_code = detect(text)
    except LangDetectException as error:
        raise UnsupportedLanguageError(
            "The agreement language could not be detected."
        ) from error

    language = SUPPORTED_LANGUAGE_CODES.get(detected_code)

    if language is None:
        raise UnsupportedLanguageError(
            "ClearTerms currently supports only English, French, and Arabic."
        )

    return language