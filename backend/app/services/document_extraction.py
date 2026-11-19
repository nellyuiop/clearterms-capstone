from io import BytesIO

import pymupdf
from docx import Document


class DocumentExtractionError(Exception):
    """Raised when text cannot be extracted from an uploaded document."""


def extract_pdf_text(file_content: bytes) -> str:
    """Extract text from a machine-readable PDF file."""
    try:
        with pymupdf.open(stream=file_content, filetype="pdf") as document:
            pages = [page.get_text("text") for page in document]
    except Exception as exc:
        raise DocumentExtractionError(
            "The PDF could not be opened or read."
        ) from exc

    return _clean_text("\n".join(pages))


def extract_docx_text(file_content: bytes) -> str:
    """Extract paragraphs and table content from a DOCX file."""
    try:
        document = Document(BytesIO(file_content))

        sections = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        for table in document.tables:
            for row in table.rows:
                row_text = " | ".join(
                    cell.text.strip()
                    for cell in row.cells
                    if cell.text.strip()
                )
                if row_text:
                    sections.append(row_text)

    except Exception as exc:
        raise DocumentExtractionError(
            "The DOCX file could not be opened or read."
        ) from exc

    return _clean_text("\n".join(sections))


def _clean_text(text: str) -> str:
    """Remove unnecessary whitespace while preserving separate lines."""
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n".join(line for line in lines if line).strip()