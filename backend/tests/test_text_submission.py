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
    assert response.json() == {
        "source_type": "pasted_text",
        "detected_language": expected_language,
        "character_count": len(text),
    }


def test_submit_text_rejects_short_text() -> None:
    response = client.post(
        "/api/agreements/text",
        json={"text": "Too short"},
    )

    assert response.status_code == 422


def test_submit_text_rejects_unsupported_language() -> None:
    response = client.post(
        "/api/agreements/text",
        json={
            "text": (
                "Este contrato obliga al cliente a pagar la tarifa "
                "mensual antes del primer día de cada mes."
            )
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"] == (
        "ClearTerms currently supports only English, French, and Arabic."
    )