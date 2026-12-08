from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.models.submission import (
    DocumentSubmissionResponse,
    TextSubmissionRequest,
    TextSubmissionResponse,
    AgreementComparisonRequest,
)
from app.services.analysis_validation import validate_analysis
from app.services.clause_segmentation import segment_clauses
from app.services.document_extraction import (
    DocumentExtractionError,
    extract_docx_text,
    extract_pdf_text,
)
from app.services.language_detection import (
    UnsupportedLanguageError,
    detect_supported_language,
)
from app.services.mock_analysis import analyze_clauses
from app.models.analysis import AgreementComparison
from app.services.agreement_comparison import compare_agreements

router = APIRouter(prefix="/agreements", tags=["agreements"])

MAX_FILE_SIZE = 10 * 1024 * 1024
MAX_TEXT_LENGTH = 400_000


@router.post("/text", response_model=TextSubmissionResponse)
def submit_text_agreement(
    submission: TextSubmissionRequest,
) -> TextSubmissionResponse:
    try:
        language = detect_supported_language(submission.text)
    except UnsupportedLanguageError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    clauses = segment_clauses(submission.text)
    analysis = analyze_clauses(clauses, language)
    validate_analysis(analysis)

    return TextSubmissionResponse(
        detected_language=language,
        character_count=len(submission.text),
        clause_count=len(clauses),
        clauses=clauses,
        analysis=analysis,
    )
@router.post("/compare", response_model=AgreementComparison)
def compare_agreement_versions(
    comparison: AgreementComparisonRequest,
) -> AgreementComparison:
    return compare_agreements(
        comparison.original_text,
        comparison.revised_text,
    )

@router.post("/upload", response_model=DocumentSubmissionResponse)
async def upload_agreement(
    file: UploadFile = File(...),
) -> DocumentSubmissionResponse:
    filename = file.filename or ""
    file_extension = Path(filename).suffix.lower()

    if file_extension not in {".pdf", ".docx"}:
        raise HTTPException(
            status_code=415,
            detail="Only PDF and DOCX files are supported.",
        )

    file_content = await file.read(MAX_FILE_SIZE + 1)
    await file.close()

    if not file_content:
        raise HTTPException(
            status_code=422,
            detail="The uploaded file is empty.",
        )

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="The uploaded file must not exceed 10 MB.",
        )

    try:
        if file_extension == ".pdf":
            extracted_text = extract_pdf_text(file_content)
            file_type = "pdf"
        else:
            extracted_text = extract_docx_text(file_content)
            file_type = "docx"
    except DocumentExtractionError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    if len(extracted_text) < 50:
        raise HTTPException(
            status_code=422,
            detail=(
                "The document does not contain enough machine-readable text. "
                "Scanned documents are not supported yet."
            ),
        )

    if len(extracted_text) > MAX_TEXT_LENGTH:
        raise HTTPException(
            status_code=413,
            detail="The extracted document text exceeds 400,000 characters.",
        )

    try:
        language = detect_supported_language(extracted_text)
    except UnsupportedLanguageError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    clauses = segment_clauses(extracted_text)
    analysis = analyze_clauses(clauses, language)
    validate_analysis(analysis)

    return DocumentSubmissionResponse(
        filename=filename,
        file_type=file_type,
        detected_language=language,
        character_count=len(extracted_text),
        clause_count=len(clauses),
        clauses=clauses,
        analysis=analysis,
    )