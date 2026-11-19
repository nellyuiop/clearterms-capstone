from io import BytesIO

import pymupdf
from docx import Document
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)

AGREEMENT_TEXT = (
    "This agreement requires payment within thirty days. "
    "It automatically renews every year unless either party "
    "provides written cancellation notice at least thirty days in advance."
)


def create_pdf(text: str) -> bytes:
    document = pymupdf.open()
    page = document.new_page()
    page.insert_textbox(
        pymupdf.Rect(72, 72, 540, 750),
        text,
        fontsize=11,
    )
    file_content = document.tobytes()
    document.close()
    return file_content


def create_docx(text: str) -> bytes:
    file_stream = BytesIO()
    document = Document()
    document.add_paragraph(text)
    document.save(file_stream)
    return file_stream.getvalue()


def test_upload_pdf():
    response = client.post(
        "/api/agreements/upload",
        files={
            "file": (
                "agreement.pdf",
                create_pdf(AGREEMENT_TEXT),
                "application/pdf",
            )
        },
    )

    assert response.status_code == 200
    assert response.json()["source_type"] == "uploaded_file"
    assert response.json()["file_type"] == "pdf"
    assert response.json()["detected_language"] == "en"
    assert response.json()["character_count"] >= 50


def test_upload_docx():
    response = client.post(
        "/api/agreements/upload",
        files={
            "file": (
                "agreement.docx",
                create_docx(AGREEMENT_TEXT),
                (
                    "application/vnd.openxmlformats-officedocument."
                    "wordprocessingml.document"
                ),
            )
        },
    )

    assert response.status_code == 200
    assert response.json()["filename"] == "agreement.docx"
    assert response.json()["file_type"] == "docx"
    assert response.json()["detected_language"] == "en"


def test_reject_unsupported_file_type():
    response = client.post(
        "/api/agreements/upload",
        files={"file": ("agreement.txt", b"Agreement text", "text/plain")},
    )

    assert response.status_code == 415
    assert response.json()["detail"] == (
        "Only PDF and DOCX files are supported."
    )


def test_reject_empty_file():
    response = client.post(
        "/api/agreements/upload",
        files={"file": ("agreement.pdf", b"", "application/pdf")},
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "The uploaded file is empty."