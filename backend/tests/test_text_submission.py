import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


@pytest.mark.parametrize(
    ("text", "expected_language"),
    [
        (
            "This agreement requires the customer to pay the monthly "
            "subscription fee before the first day of each month.",
            "en",
        ),
        (
            "Le présent contrat oblige le client à payer les frais "
            "mensuels avant le premier jour de chaque mois.",
            "fr",
        ),
        (
            "يلتزم العميل بموجب هذا العقد بدفع رسوم الاشتراك الشهرية "
            "قبل اليوم الأول من كل شهر دون أي تأخير.",
            "ar",
        ),
    ],
)
def test_submit_text_detects_supported_languages(
    text: str,
    expected_language: str,
) -> None:
    response = client.post(
        "/api/agreements/text",
        json={"text": text},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["source_type"] == "pasted_text"
    assert data["detected_language"] == expected_language
    assert data["character_count"] == len(text)
    assert data["clause_count"] == 1
    assert len(data["clauses"]) == 1

    clause = data["clauses"][0]

    assert clause["clause_id"] == "CL-001"
    assert clause["order"] == 0
    assert clause["text"] == text
    assert clause["start_character"] == 0
    assert clause["end_character"] == len(text)


def test_submit_text_rejects_short_input() -> None:
    response = client.post(
        "/api/agreements/text",
        json={"text": "This text is too short."},
    )

    assert response.status_code == 422


def test_submit_text_rejects_unsupported_language() -> None:
    response = client.post(
        "/api/agreements/text",
        json={
            "text": (
                "Este contrato requiere que el cliente pague la tarifa "
                "mensual antes del primer día de cada mes."
            )
        },
    )

    assert response.status_code == 422