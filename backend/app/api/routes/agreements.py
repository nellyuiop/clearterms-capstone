from fastapi import APIRouter, HTTPException

from app.models.submission import (
    TextSubmissionRequest,
    TextSubmissionResponse,
)
from app.services.language_detection import (
    UnsupportedLanguageError,
    detect_supported_language,
)


router = APIRouter(prefix="/agreements", tags=["agreements"])

#The frontend sends text using POST.
@router.post("/text", response_model=TextSubmissionResponse)
def submit_text_agreement(
    submission: TextSubmissionRequest,
) -> TextSubmissionResponse:
    try:
        language = detect_supported_language(submission.text)
    except UnsupportedLanguageError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

    return TextSubmissionResponse(
        detected_language=language,
        character_count=len(submission.text),
    )
#Pydantic validates its length.The service detects its language. An unsupported or undetectable language returns HTTP 422. Valid text returns the language and character count. POST /api/agreements/text