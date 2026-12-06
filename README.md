
# QueueReady

## Project Overview

QueueReady is an AI-assisted workforce planning and training recommendation platform designed to identify workforce skill gaps, assess staffing needs, and generate explainable employee training recommendations.

The system uses rule-based recommendation logic to support workforce development while maintaining human oversight through supervisor approval and rejection.

## Project Objectives

- Maintain employee skills and workforce information.
- Identify workforce coverage gaps.
- Evaluate staffing shortages.
- Generate explainable training recommendations.
- Allow supervisors to approve or reject recommendations.
- Maintain reliable API functionality through automated testing.
- Support maintainable and scalable software development.

## Development Team

| Team Member | Role |
|---|---|
| Porsha | Lead Architect |
| Natasha | Integration Lead |
| Jordan Leach | Interface Designer |

Developed for CMSC 495 at the University of Maryland Global Campus (UMGC).

## Technologies Used

- Python 3.11
- Flask
- REST API
- JSON
- Pytest
- GitHub
- GitHub Actions

## System Architecture

QueueReady follows a conceptual layered architecture consisting of four primary layers.

### Presentation Layer

Provides REST API endpoints for interacting with application functionality.

### Business Logic Layer

Handles employee management, workforce gap calculations, request validation, and supervisor decisions.

### AI Recommendation Layer

Evaluates workforce shortages and transferable employee skills to generate explainable training recommendations.

### Data Layer

Manages simulated employee profiles, predefined staffing requirements, and in-memory recommendation records.

The current implementation combines several of these responsibilities within app.py.

## Implemented Features

- Employee profile retrieval
- Employee skill updates
- Staffing requirements retrieval
- Dynamic workforce gap analysis
- Rule-based AI training recommendations
- Transferable skill evaluation
- Workforce shortage prioritization
- Recommendation explanations
- Supervisor approval and rejection
- Duplicate recommendation review prevention
- Dynamic recommendation updates
- Supervisor decision preservation
- Request validation and error handling
- Automated testing and continuous integration

## Repository Structure

```text
QueueReady/
├── .github/
│   └── workflows/
├── docs/
│   ├── AI_Integration_Test_Plan.md
│   ├── AI_Logic_Specification.md
│   ├── API_Interface_Specification.md
│   ├── Alpha_MVP.md
│   ├── README.md
│   └── Technical_Debt_Register.md
├── tests/
│   └── test_app.py
├── .gitignore
├── app.py
├── requirements.txt
├── staffing_needs.py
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

The Flask REST API will be available locally at:

```text
http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Verify API availability |
| GET | /employees | Retrieve employee profiles |
| POST | /skills | Update employee skills |
| GET | /forecast | Retrieve staffing requirements |
| GET | /gaps | Retrieve workforce coverage gaps |
| GET | /recommendations | Retrieve training recommendations |
| GET | /recommendations/{id}/explanation | Retrieve recommendation explanation |
| POST | /recommendation/approve | Approve or reject recommendations |

Additional API documentation is available in the [API Interface Specification](docs/API_Interface_Specification.md).

## AI Recommendation Workflow

1. Retrieve employee skills.
2. Retrieve predefined staffing requirements.
3. Calculate workforce shortages.
4. Identify transferable employee skills.
5. Evaluate employee eligibility.
6. Prioritize eligible workforce gaps.
7. Generate training recommendations.
8. Provide recommendation explanations.
9. Make recommendations available for supervisor review.
10. Record supervisor decisions.

The recommendation engine uses predefined rules rather than a trained machine-learning model.

## Automated Testing

QueueReady uses Pytest to verify employee management, workforce gap calculations, recommendation generation, explainability, supervisor review, and API validation.

Run the automated test suite using:

```bash
python -m pytest -v
```

### Verified Test Results

| Metric | Alpha Release | Updated Implementation |
|---|---:|---:|
| API endpoints | 5 | 8 |
| Automated tests | 10 | 25 |
| Passed tests | 10 | 25 |
| Failed tests | 0 | 0 |
| Success rate | 100% | 100% |
| Test execution time | 0.10 seconds | 0.11 seconds |

The automated test suite increased by 150 percent while maintaining a 100 percent pass rate.

Updated results were verified through GitHub Actions on December 6, 2026.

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

Automated production deployment is not currently implemented.

## Project Documentation

- [Documentation Index](docs/README.md)
- [Alpha MVP Definition](docs/Alpha_MVP.md)
- [AI Logic Specification](docs/AI_Logic_Specification.md)
- [AI Integration Test Plan](docs/AI_Integration_Test_Plan.md)
- [API Interface Specification](docs/API_Interface_Specification.md)
- [Technical Debt Register](docs/Technical_Debt_Register.md)

## Security and Ethical Considerations

QueueReady provides explainable recommendations and requires human review before recommendations are marked as approved.

The application is intended to support workforce development decisions rather than independently make employment decisions.

Future security and ethical improvements include:

- Supervisor authentication and authorization
- Secure employee data storage
- Recommendation fairness evaluation
- Expanded security testing
- Employee privacy protections
- Improved accountability and audit logging

## Known Limitations

- Recommendations use predefined rules rather than a trained machine-learning model.
- Employee and recommendation data are simulated and stored in memory.
- Data changes are not preserved after application restart.
- Supervisor authentication and authorization are not implemented.
- Staffing requirements are predefined rather than predictively generated.
- Employee skill proficiency is validated but not persistently stored.
- Certifications and training history are not evaluated by the recommendation engine.
- User-facing warnings for missing employee skills are not implemented.
- Recommendation lifecycle management requires further development.
- A complete graphical user interface is not implemented.
- Automated testing does not cover every planned integration scenario.
- Automated production deployment is not implemented.

## Future Improvements

- Integrate a persistent workforce database.
- Implement secure authentication and role-based authorization.
- Implement predictive workforce forecasting.
- Improve recommendation generation and personalization.
- Incorporate certifications and training history.
- Improve recommendation lifecycle management.
- Expand automated testing and security validation.
- Develop a complete user-facing interface.
- Implement automated deployment.

## Final Project Status

- Eight REST API endpoints implemented
- Workforce gap analysis integrated
- Explainable AI recommendations implemented
- Supervisor review workflow implemented
- 25 automated tests successfully passed
- Continuous integration configured
- Technical limitations documented

## Academic Project

QueueReady was developed as a collaborative software engineering project at the University of Maryland Global Campus (UMGC).

The project demonstrates software architecture, API development, AI-assisted decision support, automated testing, continuous integration, and collaborative software development.
