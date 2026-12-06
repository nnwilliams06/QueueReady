# QueueReady

## Project Overview

QueueReady is an AI-assisted workforce planning and training recommendation platform designed to help organizations identify workforce skill gaps, assess staffing needs, and recommend employee training opportunities. The system uses rule-based recommendation logic to support workforce development while maintaining human oversight through supervisor approval and rejection.

## Project Objectives

- Maintain employee skills and workforce information.
- Support workforce gap identification.
- Generate explainable training recommendations.
- Allow supervisors to approve or reject recommendations.
- Maintain reliable API functionality through automated testing.
- Support maintainable and scalable software development.

## Development Team

| Team Member | Role |
|-------------|------|
| Porsha | Lead Architect |
| Natasha | Integration Lead |
| Jordan Leach | Interface Designer |

## Technologies Used

- Python 3.11
- Flask
- REST API
- JSON
- Pytest
- GitHub
- GitHub Actions

## System Architecture

QueueReady follows a layered architectural design consisting of:

- Presentation Layer: Supports communication between users and application interfaces.
- Business Logic Layer: Handles employee information and supervisor decisions.
- AI Recommendation Layer: Generates rule-based training recommendations and explanations.
- Data Layer: Maintains simulated employee information, staffing requirements, and recommendation records.

## Implemented Features

- Employee profile retrieval
- Employee skill updates
- Rule-based training recommendations
- Recommendation explanations
- Supervisor approval and rejection
- Request validation and error handling
- Duplicate recommendation review prevention
- Automated API testing

## Repository Structure

```text
QueueReady/
├── .github/
│   └── workflows/
├── docs/
│   ├── AI_Integration_Test_Plan.md
│   ├── AI_Logic_Specification.md
│   ├── Alpha_MVP.md
│   ├── API_Interface_Specification.md
│   ├── Technical_Debt_Register.md
│   └── README.md
├── tests/
│   └── test_app.py
├── .gitignore
├── app.py
├── staffing_needs.py
├── requirements.txt
├── scr_README.md
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11 or compatible version
- pip
- Git

### Clone the Repository

```bash
git clone https://github.com/nnwilliams06/QueueReady.git
cd QueueReady
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

The Flask API will be available locally at:

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Verify API availability |
| GET | /employees | Retrieve employee profiles |
| POST | /skills | Add employee skills |
| GET | /recommendations | Retrieve training recommendations |
| POST | /recommendation/approve | Approve or reject recommendations |

Additional API documentation is available in the [API Interface Specification](docs/API_Interface_Specification.md).

## Automated Testing

QueueReady uses Pytest to verify application functionality, request validation, and supervisor review behavior.

Run the automated test suite using:

```bash
python -m pytest -v
```

### Verified Test Results

| Metric | Result |
|--------|--------|
| Total tests | 10 |
| Passed | 10 |
| Failed | 0 |
| Success rate | 100% |
| Test execution time | 0.10 seconds |

These results were recorded during GitHub Actions workflow run #13.

## Continuous Integration

QueueReady uses GitHub Actions to automate application testing.

The workflow performs the following operations:

1. Checks out the repository.
2. Configures Python 3.11.
3. Installs project dependencies.
4. Executes the automated Pytest test suite.
5. Reports test results.

The workflow runs automatically on pushes and pull requests and supports manual execution.

[View GitHub Actions Results](https://github.com/nnwilliams06/QueueReady/actions)

Automated deployment is not currently implemented.

## Project Documentation

- [Alpha MVP Definition](docs/Alpha_MVP.md)
- [AI Logic Specification](docs/AI_Logic_Specification.md)
- [AI Integration Test Plan](docs/AI_Integration_Test_Plan.md)
- [API Interface Specification](docs/API_Interface_Specification.md)
- [Technical Debt Register](docs/Technical_Debt_Register.md)

## Known Limitations

- Recommendations use predefined rules rather than a trained machine-learning model.
- Employee and recommendation data are simulated and stored in memory.
- Data changes are not preserved after application restart.
- Supervisor authentication and authorization are not implemented.
- Staffing requirements are predefined.
- Dynamic forecasting and coverage gap integration remain incomplete.
- Employee skill proficiency is validated but not persistently stored.
- Automated testing does not yet cover every planned AI integration scenario.

## Future Improvements

- Integrate a persistent workforce database.
- Implement secure authentication and role-based authorization.
- Expand workforce forecasting and coverage gap analysis.
- Improve recommendation generation and personalization.
- Expand automated testing and security validation.
- Develop a complete user-facing interface.
- Implement automated deployment.

## Academic Project

QueueReady was developed as a collaborative software engineering project at the University of Maryland Global Campus (UMGC).

The project demonstrates software architecture, API development, AI-assisted decision support, automated testing, continuous integration, and collaborative software development.
