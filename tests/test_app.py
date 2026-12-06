from copy import deepcopy

import pytest

from app import (
    app,
    employees,
    recommendations,
    analyze_workforce_gaps,
    generate_recommendation,
    refresh_recommendations
)


# Preserve the original employee data.
original_employees = deepcopy(employees)


@pytest.fixture
def client():
    app.config["TESTING"] = True

    # Reset application data before each test.
    employees.clear()
    employees.update(deepcopy(original_employees))

    recommendations.clear()
    refresh_recommendations()

    with app.test_client() as test_client:
        yield test_client

    # Restore application data after each test.
    employees.clear()
    employees.update(deepcopy(original_employees))

    recommendations.clear()
    refresh_recommendations()


# Original API tests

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


# Staffing and workforce gap tests

def test_get_forecast(client):
    response = client.get("/forecast")
    data = response.get_json()

    assert response.status_code == 200
    assert "staffingNeeds" in data
    assert data["staffingNeeds"]["Networking"] == 3


def test_get_workforce_gaps(client):
    response = client.get("/gaps")

    assert response.status_code == 200
    assert len(response.get_json()) == 5


def test_workforce_gap_calculation(client):
    gaps = analyze_workforce_gaps()

    networking = next(
        gap for gap in gaps
        if gap["skill"] == "Networking"
    )

    assert networking["required"] == 3
    assert networking["available"] == 1
    assert networking["shortage"] == 2
    assert networking["priority"] == "High"


# AI recommendation integration tests

def test_valid_workforce_gap_recommendation(client):
    gap = {
        "skill": "Cybersecurity",
        "required": 2,
        "available": 0,
        "shortage": 2,
        "priority": "High"
    }

    result = generate_recommendation(
        employees["EMP001"], gap
    )

    assert result is not None
    assert result["workforceGap"] == "Cybersecurity Operations"
    assert result["priority"] == "High"
    assert result["explanation"]


def test_no_coverage_gap(client):
    gap = {
        "skill": "Cybersecurity",
        "required": 2,
        "available": 2,
        "shortage": 0,
        "priority": "None"
    }

    result = generate_recommendation(
        employees["EMP001"], gap
    )

    assert result is None


def test_employee_not_qualified(client):
    gap = {
        "skill": "Cybersecurity",
        "required": 2,
        "available": 0,
        "shortage": 2,
        "priority": "High"
    }

    result = generate_recommendation(
        employees["EMP002"], gap
    )

    assert result is None


def test_missing_employee_skills(client):
    employee = {
        "employeeId": "EMP003",
        "name": "Test Employee"
    }

    result = generate_recommendation(employee)

    assert result is None


def test_empty_employee_skills(client):
    employee = {
        "employeeId": "EMP003",
        "skills": []
    }

    result = generate_recommendation(employee)

    assert result is None


def test_recommendation_explanation(client):
    response = client.get(
        "/recommendations/REC001/explanation"
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["recommendationId"] == "REC001"
    assert data["explanation"]


def test_invalid_recommendation_explanation(client):
    response = client.get(
        "/recommendations/INVALID/explanation"
    )

    assert response.status_code == 404


def test_dynamic_recommendation_update(client):
    response = client.post("/skills", json={
        "employeeId": "EMP002",
        "skill": "Python",
        "proficiencyLevel": "Intermediate"
    })

    assert response.status_code == 200

    results = client.get("/recommendations").get_json()

    recommendation = next(
        (
            item for item in results
            if item["employeeId"] == "EMP002"
        ),
        None
    )

    assert recommendation is not None
    assert recommendation["workforceGap"] == "Data Analysis"


def test_preserve_supervisor_decision(client):
    response = client.post("/recommendation/approve", json={
        "recommendationId": "REC001",
        "supervisorId": "SUP001",
        "decision": "approve"
    })

    assert response.status_code == 200

    client.post("/skills", json={
        "employeeId": "EMP001",
        "skill": "Python",
        "proficiencyLevel": "Intermediate"
    })

    assert recommendations["REC001"]["status"] == "Approved"
    assert recommendations["REC001"]["reviewedBy"] == "SUP001"


# Additional API validation tests

def test_invalid_supervisor_decision(client):
    response = client.post("/recommendation/approve", json={
        "recommendationId": "REC001",
        "supervisorId": "SUP001",
        "decision": "invalid"
    })

    assert response.status_code == 400


def test_missing_proficiency_level(client):
    response = client.post("/skills", json={
        "employeeId": "EMP001",
        "skill": "Python"
    })

    assert response.status_code == 400


def test_duplicate_skill_prevention(client):
    response = client.post("/skills", json={
        "employeeId": "EMP001",
        "skill": "Networking",
        "proficiencyLevel": "Advanced"
    })

    assert response.status_code == 200

    skills = response.get_json()["employee"]["skills"]

    assert skills.count("Networking") == 1
