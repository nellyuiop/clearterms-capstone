from enum import StrEnum

from pydantic import BaseModel, Field
from typing import Literal

class SupportedLanguage(StrEnum):
    ENGLISH = "en"
    FRENCH = "fr"
    ARABIC = "ar"


class AnalysisCategory(StrEnum):
    PAYMENTS = "payments"
    OBLIGATIONS = "obligations"
    DEADLINES = "deadlines"
    AUTOMATIC_RENEWALS = "automatic_renewals"
    CANCELLATION = "cancellation"
    DATA_USAGE = "data_usage"
    RESTRICTIONS = "restrictions"


class Certainty(StrEnum):
    CONFIRMED = "confirmed"
    UNCERTAIN = "uncertain"
    NOT_CLEARLY_STATED = "not_clearly_stated"


class Clause(BaseModel):
    clause_id: str
    order: int = Field(ge=0)
    text: str = Field(min_length=1)
    start_character: int | None = Field(default=None, ge=0)
    end_character: int | None = Field(default=None, ge=1)
    page_number: int | None = Field(default=None, ge=1)
    section_title: str | None = None


class SummaryItem(BaseModel):
    category: AnalysisCategory
    explanation: str = Field(min_length=1)
    certainty: Certainty
    evidence_clause_ids: list[str]


class AgreementAnalysis(BaseModel):
    language: SupportedLanguage
    clauses: list[Clause]
    summary_items: list[SummaryItem]
class ClauseChange(BaseModel):
    change_type: Literal["added", "removed", "modified"]
    old_clause: Clause | None = None
    new_clause: Clause | None = None


class AgreementComparison(BaseModel):
    changes: list[ClauseChange]
    added_count: int = Field(ge=0)
    removed_count: int = Field(ge=0)
    modified_count: int = Field(ge=0)
