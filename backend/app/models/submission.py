from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.models.analysis import SupportedLanguage

#@description: describes what the frontend sends, Empty or extremely short text is rejected because language detection would be unreliable
class TextSubmissionRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(min_length=50, max_length=200_000)

#@description: defines what the backend returns: the source type, detected language, and character count
class TextSubmissionResponse(BaseModel):
    source_type: Literal["pasted_text"] = "pasted_text"
    detected_language: SupportedLanguage
    character_count: int = Field(ge=50)
    # Describes the result returned after a PDF or DOCX is uploaded and read.
class DocumentSubmissionResponse(BaseModel):
    source_type: Literal["uploaded_file"] = "uploaded_file"
    filename: str
    file_type: Literal["pdf", "docx"]
    detected_language: SupportedLanguage
    character_count: int = Field(ge=50)