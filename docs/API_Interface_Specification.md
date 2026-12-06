# QueueReady — API Interface Specification

## 1. Overview

QueueReady provides a REST API that supports employee skills management, workforce planning, gap analysis, explainable training recommendations, and supervisor review.

The API is implemented using Python and Flask and communicates through JSON.

## 2. Base URL

Local development:

http://127.0.0.1:5000

Content Type: application/json

## 3. API Endpoint Summary

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application status |
| GET | /employees | Retrieve employee profiles |
| POST | /skills | Update employee skills |
| GET | /forecast | Retrieve staffing requirements |
| GET | /gaps | Retrieve workforce coverage gaps |
| GET | /recommendations | Retrieve training recommendations |
| GET | /recommendations/{id}/explanation | Retrieve recommendation explanation |
| POST | /recommendation/approve | Approve or reject a recommendation |

## 4. Application Status

### GET /

Returns application information and API availability.

Response: 200 OK

    {
      "application": "QueueReady",
      "release": "Final Portfolio",
      "status": "API running"
    }

## 5. Employee Management

### GET /employees

Returns employee profiles containing:

- Employee identifier
- Employee name
- Current skills
- Certifications
- Training history

Response: 200 OK

Example response:

    [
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
    ]

### POST /skills

Updates an existing employee's skills and refreshes pending recommendations.

Request:

    {
      "employeeId": "EMP002",
      "skill": "Python",
      "proficiencyLevel": "Intermediate"
    }

Required fields:

- employeeId
- skill
- proficiencyLevel

Response: 200 OK

The response includes a confirmation message, updated employee profile, and submitted proficiency level.

Validation:

- Required fields must contain valid nonempty strings.
- Duplicate skills are prevented.
- Unknown employee identifiers return 404.
- Invalid requests return 400.

The proficiency level is validated and returned but is not persistently stored.

## 6. Staffing Requirements

### GET /forecast

Returns predefined workforce staffing requirements.

Response: 200 OK

    {
      "forecastType": "Predefined staffing requirements",
      "staffingNeeds": {
        "Networking": 3,
        "Information Assurance": 2,
        "Customer Service": 4,
        "Cybersecurity": 2,
        "Data Analysis": 2
      }
    }

This endpoint currently uses predefined requirements rather than predictive forecasting.

## 7. Workforce Gap Analysis

### GET /gaps

Returns calculated workforce coverage gaps.

Response: 200 OK

Example response entry:

    {
      "skill": "Networking",
      "required": 3,
      "available": 1,
      "shortage": 2,
      "priority": "High"
    }

Priority classification:

- High: Shortage of two or more employees.
- Medium: Shortage of one employee.
- None: No staffing shortage.

## 8. AI Training Recommendations

### GET /recommendations

Returns generated training recommendations and their review statuses.

Response: 200 OK

Example response:

    [
      {
        "recommendationId": "REC001",
        "employeeId": "EMP001",
        "workforceGap": "Cybersecurity Operations",
        "recommendedTraining": "Cybersecurity Fundamentals",
        "priority": "High",
        "explanation": "Employee skills in Networking, Information Assurance align with a workforce shortage of 2 employee(s) in Cybersecurity.",
        "status": "Pending Review"
      }
    ]

Recommendations are generated using:

- Current employee skills.
- Workforce staffing shortages.
- Transferable skill relationships.
- Workforce gap priorities.

## 9. Recommendation Explainability

### GET /recommendations/{id}/explanation

Returns the explanation associated with a specific recommendation.

Example request:

GET /recommendations/REC001/explanation

Response: 200 OK

    {
      "recommendationId": "REC001",
      "workforceGap": "Cybersecurity Operations",
      "explanation": "Employee skills in Networking, Information Assurance align with a workforce shortage of 2 employee(s) in Cybersecurity."
    }

An unknown recommendation identifier returns 404.

## 10. Supervisor Review

### POST /recommendation/approve

Allows a supervisor to approve or reject an existing recommendation.

Request:

    {
      "recommendationId": "REC001",
      "supervisorId": "SUP001",
      "decision": "approve"
    }

Required fields:

- recommendationId
- supervisorId
- decision

Accepted decisions:

- approve
- reject

Response: 200 OK

The response includes a confirmation message and the updated recommendation.

Recommendation statuses:

- Pending Review
- Approved
- Rejected

Validation:

- Invalid requests return 400.
- Unknown recommendation identifiers return 404.
- Previously reviewed recommendations return 409.
- Supervisor identifiers are recorded with review decisions.
- Existing supervisor decisions are preserved during recommendation refreshes.

Supervisor authentication and authorization are not currently implemented.

## 11. HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 400 | Invalid request or missing required information |
| 404 | Employee or recommendation not found |
| 409 | Recommendation already reviewed |

## 12. Automated API Testing

The application is tested using Pytest and GitHub Actions.

Verified results:

- Total automated application tests: 25
- Passed: 25
- Failed: 0
- Success rate: 100%
- Execution time: 0.11 seconds

Verification date: December 6, 2026.

Run automated tests locally:

    python -m pytest -v

GitHub Actions:

https://github.com/nnwilliams06/QueueReady/actions

## 13. Current Limitations

- Workforce data is simulated.
- Data is stored in memory.
- Predictive forecasting is not implemented.
- Recommendations use predefined rules.
- Authentication and role-based authorization are not implemented.
- Employee proficiency levels are not persistently stored.
- Certifications and training history are not evaluated by the recommendation engine.
- Recommendation lifecycle management requires further development.
- Automated production deployment is not implemented.

## 14. Future API Enhancements

- Persistent database integration.
- Secure authentication and authorization.
- Predictive workforce forecasting.
- Expanded employee profile management.
- Certification and training history integration.
- Improved recommendation lifecycle management.
- Additional security and performance testing.

## 15. Conclusion

The updated QueueReady REST API provides eight endpoints supporting employee skills management, workforce gap analysis, explainable training recommendations, and supervisor review.

The expanded automated test suite verifies implemented functionality and provides a foundation for future system development.
