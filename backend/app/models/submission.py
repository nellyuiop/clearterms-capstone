from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.models.analysis import (
    AgreementAnalysis,
    Clause,
    SupportedLanguage,
)


class TextSubmissionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(min_length=50, max_length=400_000)


class TextSubmissionResponse(BaseModel):
    source_type: Literal["pasted_text"] = "pasted_text"
    detected_language: SupportedLanguage
    character_count: int = Field(ge=50)
    clause_count: int = Field(ge=1)
    clauses: list[Clause]
    analysis: AgreementAnalysis


class DocumentSubmissionResponse(BaseModel):
    source_type: Literal["uploaded_file"] = "uploaded_file"
    filename: str = Field(min_length=1)
    file_type: Literal["pdf", "docx"]
    detected_language: SupportedLanguage
    character_count: int = Field(ge=50)
    clause_count: int = Field(ge=1)
    clauses: list[Clause]
    analysis: AgreementAnalysis
class AgreementComparisonRequest(BaseModel):
    original_text: str = Field(
        min_length=50,
        max_length=400_000,
    )
    revised_text: str = Field(
        min_length=50,
        max_length=400_000,
    )