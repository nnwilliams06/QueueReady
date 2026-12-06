# QueueReady — User Manual

## 1. Introduction

QueueReady is a workforce management prototype designed to identify staffing shortages, evaluate employee skills, recommend training opportunities, and support supervisor decision-making.

## 2. System Requirements

- Python 3.9 or later
- Git
- pip
- Terminal or command prompt
- Web browser or API testing tool

## 3. Installation

Clone the repository:

```bash
git clone https://github.com/nnwilliams06/QueueReady.git
cd QueueReady
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows Command Prompt:

```bash
.venv\Scripts\activate.bat
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 4. Starting QueueReady

Run the application:

```bash
python app.py
```

Open the following address in a web browser:

http://127.0.0.1:5000

The application returns a JSON response confirming that the API is running.

## 5. Available Features

| Feature | Method | Endpoint |
|---|---|---|
| Application status | GET | / |
| Employee profiles | GET | /employees |
| Employee skill updates | POST | /skills |
| Staffing requirements | GET | /forecast |
| Workforce gap analysis | GET | /gaps |
| Training recommendations | GET | /recommendations |
| Recommendation explanation | GET | /recommendations/REC001/explanation |
| Supervisor decisions | POST | /recommendation/approve |

## 6. Employee Skill Management

Users can retrieve employee profiles by visiting:

http://127.0.0.1:5000/employees

To update an employee's skills, execute:

```bash
curl -X POST http://127.0.0.1:5000/skills \
-H "Content-Type: application/json" \
-d '{"employeeId":"EMP002","skill":"Python","proficiencyLevel":"Intermediate"}'
```

The application updates the employee's skills and reevaluates pending training recommendations.

## 7. Workforce Gap Analysis

Visit:

http://127.0.0.1:5000/gaps

The application displays:

- Required staffing levels
- Available qualified employees
- Staffing shortages
- Workforce priorities

## 8. Training Recommendations

Visit:

http://127.0.0.1:5000/recommendations

QueueReady evaluates employee skills against workforce shortages using rule-based recommendation logic.

Recommendations include:

- Employee identification
- Workforce gap
- Recommended training
- Priority level
- Recommendation explanation
- Review status

## 9. Recommendation Explainability

Visit:

http://127.0.0.1:5000/recommendations/REC001/explanation

The application explains how existing employee skills relate to identified workforce shortages.

## 10. Supervisor Approval and Rejection

To approve a pending recommendation, execute:

```bash
curl -X POST http://127.0.0.1:5000/recommendation/approve \
-H "Content-Type: application/json" \
-d '{"recommendationId":"REC001","supervisorId":"SUP001","decision":"approve"}'
```

To reject a pending recommendation, use "reject" instead of "approve".

A recommendation that has already been reviewed cannot be reviewed again.

## 11. Running Automated Tests

Execute:

```bash
python -m pytest -v
```

The final automated test suite contains 25 tests.

## 12. Troubleshooting

### Missing dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

### Application unavailable

Verify that the Flask application is running and that the correct local address is being used.

### Invalid API request

Verify that the request contains valid JSON and all required fields.

### Recommendation not found

Verify that the recommendation ID exists by retrieving the recommendations endpoint.

## 13. Current System Limitations

QueueReady is an academic software prototype.

- Employee data is simulated and stored in memory.
- Application changes are not permanently saved after restarting.
- Recommendations use rule-based logic rather than trained machine learning.
- Staffing requirements are predefined rather than predictively generated.
- The current interface is API-based rather than a graphical dashboard.
- Production authentication and authorization are not implemented.
- The local Flask development server is not intended for production use.

## 14. Supporting Documentation

- [Project README](../README.md)
- [API Interface Specification](API_Interface_Specification.md)
- [Final Testing and Performance Report](Final_Testing_and_Performance_Report.md)
- [Supporting Evidence](evidence/)
- [Technical Debt Register](Technical_Debt_Register.md)
