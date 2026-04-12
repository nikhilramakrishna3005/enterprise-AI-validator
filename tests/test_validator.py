from fastapi.testclient import TestClient

from app.main import app
from app.sample_data import LEGACY_INVOICE, TRANSFORMED_INVOICE
from app.validator import compare_payloads

client = TestClient(app)


def test_compare_payloads_reports_no_issues_for_matching_payloads():
    issues = compare_payloads(LEGACY_INVOICE, TRANSFORMED_INVOICE)
    assert issues == []


def test_validate_invoice_endpoint_returns_success():
    response = client.get("/validate/invoice")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert data["confidence_score"] == 100
    assert data["issues"] == []
