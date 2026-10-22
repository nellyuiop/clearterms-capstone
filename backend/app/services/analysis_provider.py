from typing import Protocol

from app.models.analysis import AgreementAnalysis, Clause, SupportedLanguage


class AnalysisProvider(Protocol):
    """Interface implemented by the selected AI provider and by test doubles."""

    async def analyze(
        self,
        clauses: list[Clause],
        language: SupportedLanguage,
    ) -> AgreementAnalysis:
        ...

