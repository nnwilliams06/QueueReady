
import pytest
from app import app, employees, recommendations


@pytest.fixture
def client():
    app.config["TESTING"] = True

    # Reset mutable sample data before each test.
    employees["EMP001"]["skills"] = [
        "Networking", "Information Assurance"
    ]
    recommendations["REC001"]["status"] = "Pending Review"
    recommendations["REC001"].pop("reviewedBy", None)

    with app.test_client() as test_client:
        yield test_client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["application"] == "QueueReady"


def test_get_employees(client):
    response = client.get("/employees")
    assert response.status_code == 200
    assert len(response.get_json()) == 2


def test_update_employee_skill(client):
    response = client.post("/skills", json={
        "employeeId": "EMP001",
        "skill": "Python",
        "proficiencyLevel": "Intermediate"
    })
    assert response.status_code == 200
    assert "Python" in response.get_json()["employee"]["skills"]


def test_invalid_employee(client):
    response = client.post("/skills", json={
        "employeeId": "INVALID",
        "skill": "Python",
        "proficiencyLevel": "Beginner"
    })
    assert response.status_code == 404


def test_missing_skill(client):
    response = client.post("/skills", json={
        "employeeId": "EMP001",
        "proficiencyLevel": "Beginner"
    })
    assert response.status_code == 400


def test_get_recommendations(client):
    response = client.get("/recommendations")
    assert response.status_code == 200
    assert len(response.get_json()) >= 1


def test_approve_recommendation(client):
    response = client.post("/recommendation/approve", json={
        "recommendationId": "REC001",
        "supervisorId": "SUP001",
        "decision": "approve"
    })
    assert response.status_code == 200
    assert response.get_json()["recommendation"]["status"] == "Approved"


def test_reject_recommendation(client):
    response = client.post("/recommendation/approve", json={
        "recommendationId": "REC001",
        "supervisorId": "SUP001",
        "decision": "reject"
    })
    assert response.status_code == 200
    assert response.get_json()["recommendation"]["status"] == "Rejected"


def test_invalid_recommendation(client):
    response = client.post("/recommendation/approve", json={
        "recommendationId": "INVALID",
        "supervisorId": "SUP001",
        "decision": "approve"
    })
    assert response.status_code == 404


def test_duplicate_review(client):
    payload = {
        "recommendationId": "REC001",
        "supervisorId": "SUP001",
        "decision": "approve"
    }
    client.post("/recommendation/approve", json=payload)
    response = client.post("/recommendation/approve", json=payload)
    assert response.status_code == 409
