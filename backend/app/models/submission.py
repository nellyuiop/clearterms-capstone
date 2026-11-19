from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.models.analysis import Clause, SupportedLanguage


class TextSubmissionRequest(BaseModel):
    """Describes agreement text sent by the frontend."""

    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(min_length=50, max_length=200_000)


class TextSubmissionResponse(BaseModel):
    """Describes the result of processing pasted agreement text."""

    source_type: Literal["pasted_text"] = "pasted_text"
    detected_language: SupportedLanguage
    character_count: int = Field(ge=50)
    clause_count: int = Field(ge=1)
    clauses: list[Clause]


class DocumentSubmissionResponse(BaseModel):
    """Describes the result of processing a PDF or DOCX document."""

    source_type: Literal["uploaded_file"] = "uploaded_file"
    filename: str
    file_type: Literal["pdf", "docx"]
    detected_language: SupportedLanguage
    character_count: int = Field(ge=50)
    clause_count: int = Field(ge=1)
    clauses: list[Clause]