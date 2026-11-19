import re

from app.models.analysis import Clause


# Split after sentence punctuation, including Arabic punctuation.
# Also split before numbered clauses or bullet points that start on a new line.
_CLAUSE_BOUNDARY = re.compile(
    r"(?<!\d\.)(?<=[.!?;؟؛])\s+"
    r"|\n+\s*(?=(?:[-•–—]|\d+(?:\.\d+)*[.)])\s+)"
)


def segment_clauses(text: str) -> list[Clause]:
    """Split agreement text into ordered, traceable clauses."""
    if not text.strip():
        return []

    spans: list[tuple[int, int]] = []
    start = 0

    for boundary in _CLAUSE_BOUNDARY.finditer(text):
        spans.append((start, boundary.start()))
        start = boundary.end()

    spans.append((start, len(text)))

    clauses: list[Clause] = []

    for span_start, span_end in spans:
        raw_text = text[span_start:span_end]

        if not raw_text.strip():
            continue

        leading_whitespace = len(raw_text) - len(raw_text.lstrip())
        trailing_whitespace = len(raw_text) - len(raw_text.rstrip())

        clause_start = span_start + leading_whitespace
        clause_end = span_end - trailing_whitespace
        clause_text = text[clause_start:clause_end]

        clause_number = len(clauses) + 1

        clauses.append(
            Clause(
                clause_id=f"CL-{clause_number:03d}",
                order=clause_number - 1,
                text=clause_text,
                start_character=clause_start,
                end_character=clause_end,
            )
        )

    return clauses