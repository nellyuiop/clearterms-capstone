from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_text_endpoint_returns_traceable_analysis():
    text = (
        "The customer must pay a monthly fee of 50 USD. "
        "This agreement automatically renews unless cancelled "
        "within 30 days. "
        "The customer may not share confidential information."
    )

    response = client.post(
        "/api/agreements/text",
        json={"text": text},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["detected_language"] == "en"
    assert data["clause_count"] == 3
    assert len(data["clauses"]) == 3
    assert len(data["analysis"]["summary_items"]) == 7

    payments_item = next(
        item
        for item in data["analysis"]["summary_items"]
        if item["category"] == "payments"
    )

    assert payments_item["certainty"] == "confirmed"
    assert payments_item["evidence_clause_ids"] == ["CL-001"]


def test_text_endpoint_rejects_short_text():
    response = client.post(
        "/api/agreements/text",
        json={"text": "Too short."},
    )

    assert response.status_code == 422
    