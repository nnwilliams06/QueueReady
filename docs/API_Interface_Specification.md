# QueueReady — API Interface Specification

**Project:** QueueReady
**Role:** Interface Designer
**Author:** Jordan Leach
**Release:** Final Project Portfolio

## 1. Purpose

This document defines the implemented REST API endpoints, data contracts, validation requirements, error handling, and integration behavior for QueueReady.

QueueReady uses Flask to support employee skills management, rule-based training recommendations, and supervisor review.

## 2. API Configuration

- Framework: Flask
- Programming Language: Python
- Data Format: JSON
- Base URL: http://127.0.0.1:5000
- Content-Type: application/json

## 3. Endpoint Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Check application availability |
| GET | /employees | Retrieve employee profiles |
| POST | /skills | Add employee skills |
| GET | /recommendations | Retrieve training recommendations |
| POST | /recommendation/approve | Approve or reject recommendations |

## 4. Endpoint Documentation

### GET /

Returns application information and verifies API availability.

**Response: 200 OK**

```json
{
  "application": "QueueReady",
  "release": "Alpha",
  "status": "API running"
}
```

### GET /employees

Retrieves all available employee profiles.

**Response: 200 OK**

Example employee record within the returned array:

```json
{
  "employeeId": "EMP001",
  "name": "Jordan Smith",
  "skills": [
    "Networking",
    "Information Assurance"
  ],
  "certifications": [],
  "trainingHistory": []
}
```

### POST /skills

Adds a skill to an existing employee profile.

**Request Body**

```json
{
  "employeeId": "EMP001",
  "skill": "Python",
  "proficiencyLevel": "Intermediate"
}
```

**Required Fields**

| Field | Type | Description |
|-------|------|-------------|
| employeeId | String | Unique employee identifier |
| skill | String | Skill being added |
| proficiencyLevel | String | Employee proficiency level |

**Response: 200 OK**

```json
{
  "message": "Employee skill updated",
  "employee": {
    "employeeId": "EMP001",
    "name": "Jordan Smith",
    "skills": [
      "Networking",
      "Information Assurance",
      "Python"
    ],
    "certifications": [],
    "trainingHistory": []
  },
  "proficiencyLevel": "Intermediate"
}
```

**Possible Status Codes**

- 200: Employee skill successfully updated.
- 400: Missing or invalid request fields.
- 404: Employee not found.

Duplicate skills are not added to the employee profile.
Proficiency levels are validated and returned but are not persistently stored.

### GET /recommendations

Retrieves available rule-based training recommendations and their review status.

**Response: 200 OK**

```json
[
  {
    "recommendationId": "REC001",
    "employeeId": "EMP001",
    "workforceGap": "Cybersecurity Operations",
    "recommendedTraining": "Cybersecurity Fundamentals",
    "priority": "High",
    "explanation": "Existing employee skills align with the workforce shortage.",
    "status": "Pending Review"
  }
]
```

### POST /recommendation/approve

Records a supervisor's decision to approve or reject an existing recommendation.

**Request Body**

```json
{
  "recommendationId": "REC001",
  "supervisorId": "SUP001",
  "decision": "approve"
}
```

**Required Fields**

| Field | Type | Description |
|-------|------|-------------|
| recommendationId | String | Unique recommendation identifier |
| supervisorId | String | Supervisor identifier |
| decision | String | approve or reject |

**Response: 200 OK**

```json
{
  "message": "Supervisor decision recorded",
  "recommendation": {
    "recommendationId": "REC001",
    "employeeId": "EMP001",
    "workforceGap": "Cybersecurity Operations",
    "recommendedTraining": "Cybersecurity Fundamentals",
    "priority": "High",
    "explanation": "Existing employee skills align with the workforce shortage.",
    "status": "Approved",
    "reviewedBy": "SUP001"
  }
}
```

**Possible Status Codes**

- 200: Supervisor decision successfully recorded.
- 400: Missing identifiers or invalid decision.
- 404: Recommendation not found.
- 409: Recommendation has already been reviewed.

## 5. Component Interfaces

### Implemented Recommendation Function

`generate_recommendation(employee)`

Accepts an employee profile and generates a rule-based training recommendation containing:

- Workforce gap
- Recommended training
- Priority level
- Recommendation explanation

Employees possessing Networking or Information Assurance skills receive a high-priority cybersecurity training recommendation.

Other employee profiles receive a medium-priority general cross-training recommendation.

### Staffing Requirements Function

`get_staffing_needs()`

Returns a copy of predefined staffing requirements for:

- Networking
- Information Assurance
- Customer Service
- Cybersecurity
- Data Analysis

The staffing requirements module is not currently integrated into the recommendation engine.

### Planned Component Interfaces

The following interfaces were identified during architectural planning but are not fully implemented as independent functions:

- generateRecommendation(employeeProfile, workforceGap)
- getRecommendationExplanation(recommendationId)
- getForecast(workforceDemand)
- approveRecommendation(recommendationId, supervisorId, decision)

Recommendation explanations and supervisor decisions are currently supported through the implemented REST API endpoints.

## 6. HTTP Status Codes

| Status Code | Meaning |
|-------------|---------|
| 200 | Successful request |
| 400 | Invalid or incomplete request |
| 404 | Requested resource not found |
| 409 | Conflict with existing recommendation status |

## 7. Validation and Error Handling

The API implements the following validation measures:

- Validates JSON request objects.
- Rejects missing employee identifiers.
- Rejects missing skill names.
- Rejects missing proficiency levels.
- Rejects unknown employee identifiers.
- Rejects missing recommendation and supervisor identifiers.
- Restricts decisions to approve or reject.
- Rejects unknown recommendation identifiers.
- Prevents duplicate recommendation reviews.

Example error response:

```json
{
  "error": "Employee not found"
}
```

## 8. Security and Ethical Considerations

QueueReady maintains human oversight by requiring supervisor review before recommendations are marked as approved.

Implemented safeguards include:

- Request field validation.
- Controlled error responses.
- Duplicate review prevention.
- Recommendation explanations.
- Recording supervisor identifiers with review decisions.

Supervisor authentication and role-based authorization are not currently implemented. These remain important security requirements for future releases.

The recommendation engine uses predefined rules and should not be treated as an autonomous workforce decision-maker.

## 9. Automated Testing

The API is tested using Pytest and GitHub Actions.

| Test Scenario | Verified Result |
|---------------|-----------------|
| API availability | Passed |
| Employee retrieval | Passed |
| Employee skill update | Passed |
| Invalid employee identifier | Passed |
| Missing skill validation | Passed |
| Recommendation retrieval | Passed |
| Recommendation approval | Passed |
| Recommendation rejection | Passed |
| Invalid recommendation identifier | Passed |
| Duplicate recommendation review | Passed |

### Baseline Test Results

- Total tests: 10
- Passed: 10
- Failed: 0
- Success rate: 100%
- Test execution time: 0.10 seconds

These results represent the verified baseline before final repository updates.

Run the automated tests locally using:

```bash
python -m pytest -v
```

GitHub Actions automatically executes the test suite on pushes and pull requests.

[View GitHub Actions](https://github.com/nnwilliams06/QueueReady/actions)

## 10. Technical Limitations

- Employee and recommendation records are stored in memory.
- Data changes are lost when the application restarts.
- Recommendations use predefined rules.
- Dynamic workforce forecasting is not implemented.
- Staffing requirements are not integrated into recommendation generation.
- Recommendations are initialized from simulated employee data.
- Skill updates do not automatically regenerate recommendations.
- Supervisor authentication is not implemented.
- No-gap and employee qualification scenarios require further implementation and testing.
- Missing employee skills profiles require additional validation within the recommendation engine.

## 11. Future Improvements

- Implement persistent database storage.
- Integrate staffing requirements with coverage gap analysis.
- Implement dynamic recommendation generation.
- Introduce authentication and role-based authorization.
- Expand API validation and automated test coverage.
- Implement historical workforce forecasting.
- Evaluate machine-learning recommendation approaches.
- Develop a complete user-facing interface.

## 12. Conclusion

The QueueReady API provides a functional foundation for employee skills management, explainable training recommendations, and supervisor review. Automated testing verifies the existing core API functionality, while continuous integration supports reliable collaborative development.

This specification documents the implemented API behavior and distinguishes verified functionality from planned enhancements.
