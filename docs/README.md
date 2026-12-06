# QueueReady

## Workforce Readiness and AI Training Recommendation System

QueueReady is a workforce management application designed to identify staffing shortages, evaluate employee skills, and generate explainable training recommendations that support workforce readiness and operational planning.

The application combines workforce gap analysis, rule-based AI recommendations, and human oversight through an integrated REST API.

## Project Team

| Team Member | Role |
|---|---|
| Porsha | Lead Architect |
| Natasha | Integration Lead |
| Jordan | Interface Designer |

Developed for CMSC 495 at the University of Maryland Global Campus.

## Final Release Features

- Employee skills inventory management
- Employee skill updates
- Staffing requirements retrieval
- Dynamic workforce gap analysis
- Rule-based AI training recommendations
- Transferable skill evaluation
- Workforce shortage prioritization
- Recommendation explainability
- Supervisor approval and rejection
- Duplicate review prevention
- Dynamic recommendation updates
- Supervisor decision preservation
- Automated testing and continuous integration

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

## Technology Stack

- Python 3.11
- Flask
- Pytest
- GitHub
- GitHub Actions
- JSON REST API

## Repository Structure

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

## Installation and Setup

### 1. Clone the repository

    git clone https://github.com/nnwilliams06/QueueReady.git
    cd QueueReady

### 2. Install dependencies

    python -m pip install -r requirements.txt

### 3. Start the application

    python app.py

### 4. Access the application

    http://127.0.0.1:5000

The application runs locally as a Flask REST API.

## API Endpoints

| Method | Endpoint | Function |
|---|---|---|
| GET | / | Application status |
| GET | /employees | Retrieve employee profiles |
| POST | /skills | Update employee skills |
| GET | /forecast | Retrieve staffing requirements |
| GET | /gaps | Retrieve workforce coverage gaps |
| GET | /recommendations | Retrieve training recommendations |
| GET | /recommendations/{id}/explanation | Retrieve recommendation explanation |
| POST | /recommendation/approve | Approve or reject a recommendation |

## AI Recommendation Workflow

1. Retrieve employee skills.
2. Retrieve predefined staffing requirements.
3. Calculate workforce shortages.
4. Identify transferable employee skills.
5. Evaluate employee eligibility.
6. Prioritize eligible workforce gaps.
7. Generate training recommendations.
8. Provide recommendation explanations.
9. Submit recommendations for supervisor review.
10. Record supervisor decisions.

The recommendation engine uses predefined rules rather than a trained machine-learning model.

## Automated Testing

Run the complete automated test suite using:

    python -m pytest -v

The automated test suite verifies employee management, workforce gap calculations, recommendation generation, explainability, supervisor review, and API validation.

### Verified Testing Results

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

QueueReady uses GitHub Actions to automatically execute its automated test suite.

The workflow:

1. Checks out the repository.
2. Configures Python 3.11.
3. Installs application dependencies.
4. Executes the Pytest test suite.
5. Reports testing results.

The workflow supports push events, pull requests, and manual execution.

View workflow results:

https://github.com/nnwilliams06/QueueReady/actions

Automated production deployment is not currently implemented.

## Project Documentation

- [Documentation Index](docs/README.md)
- [API Interface Specification](docs/API_Interface_Specification.md)
- [AI Logic Specification](docs/AI_Logic_Specification.md)
- [AI Integration Test Plan](docs/AI_Integration_Test_Plan.md)
- [Technical Debt Register](docs/Technical_Debt_Register.md)
- [Alpha MVP Documentation](docs/Alpha_MVP.md)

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

## Current Limitations

- Employee data is simulated.
- Application data is stored in memory.
- Staffing requirements are predefined.
- Recommendations use rule-based logic.
- Supervisor authentication is not implemented.
- A complete graphical user interface is not implemented.
- Employee proficiency levels are not persistently stored.
- Certifications and training history are not evaluated by the recommendation engine.
- Recommendation lifecycle management requires further development.
- Automated production deployment is not implemented.

## Future Development

- Persistent database integration
- Predictive workforce forecasting
- Secure authentication and authorization
- Expanded employee profile management
- Complete user-facing interface
- Improved recommendation lifecycle management
- Expanded AI eligibility rules
- Machine-learning recommendation evaluation
- Continuous deployment implementation
- Additional performance and security testing

## Project Status

Final Portfolio Implementation

- Eight REST API endpoints implemented
- Workforce gap analysis integrated
- Explainable AI recommendations implemented
- Supervisor review workflow implemented
- 25 automated tests successfully passed
- Continuous integration configured
- Technical limitations documented

QueueReady establishes a functional foundation for workforce readiness planning, explainable training recommendations, and future enterprise workforce management development.
