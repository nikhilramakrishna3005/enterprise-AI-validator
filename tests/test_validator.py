from fastapi.testclient import TestClient

from app.main import app
from app.models import TransformationInput
from app.validator import validate_transformation

client = TestClient(app)


def test_validate_transformation_success():
    payload = TransformationInput(
        org_name="Contoso",
        current_state="Manual reporting workflows",
        target_state="Automated analytics platform",
        initiatives=["Build data pipeline"],
    )

    result = validate_transformation(payload)

    assert result.is_valid is True
    assert result.issues == []
    assert result.score == 100.0


def test_validate_endpoint_returns_issues_for_invalid_payload():
    response = client.post(
        "/validate",
        json={
            "org_name": "",
            "current_state": "same-state",
            "target_state": "same-state",
            "initiatives": [],
        },
    )

    assert response.status_code == 200
    data = response.json()
    assert data["is_valid"] is False
    assert data["score"] < 100
    assert len(data["issues"]) >= 2
