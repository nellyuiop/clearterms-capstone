from io import BytesIO

import pymupdf
import pytest
from docx import Document

from app.services.document_extraction import (
    DocumentExtractionError,
    extract_docx_text,
    extract_pdf_text,
)


def create_test_pdf(text: str) -> bytes:
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 72), text)
    file_content = document.tobytes()
    document.close()
    return file_content


def create_test_docx() -> bytes:
    file_stream = BytesIO()
    document = Document()
    document.add_paragraph(
        "This agreement automatically renews every year."
    )
    document.add_table(rows=1, cols=2)
    document.tables[0].cell(0, 0).text = "Cancellation"
    document.tables[0].cell(0, 1).text = "Thirty days notice"
    document.save(file_stream)
    return file_stream.getvalue()


def test_extract_pdf_text():
    file_content = create_test_pdf(
        "This agreement requires payment within thirty days."
    )

    extracted_text = extract_pdf_text(file_content)

    assert "payment within thirty days" in extracted_text


def test_extract_docx_text():
    file_content = create_test_docx()

    extracted_text = extract_docx_text(file_content)

    assert "automatically renews every year" in extracted_text
    assert "Cancellation | Thirty days notice" in extracted_text


def test_invalid_pdf_raises_error():
    with pytest.raises(DocumentExtractionError):
        extract_pdf_text(b"This is not a valid PDF file.")


def test_invalid_docx_raises_error():
    with pytest.raises(DocumentExtractionError):
        extract_docx_text(b"This is not a valid DOCX file.")