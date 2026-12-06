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

- Python
- Flask
- REST API
- JSON
- Pytest
- pytest-cov
- Coverage.py
- GitHub
- GitHub Actions
- cURL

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
│       └── python-tests.yml
├── docs/
│   ├── evidence/
│   │   ├── README.md
│   │   └── Supporting evidence screenshots
│   ├── AI_Integration_Test_Plan.md
│   ├── AI_Logic_Specification.md
│   ├── API_Interface_Specification.md
│   ├── Alpha_MVP.md
│   ├── Final_Testing_and_Performance_Report.md
│   ├── Jordan_Leach_Individual_Contributions.md
│   ├── User_Manual.md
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

- Python 3.9 or later
- Python 3.11 recommended
- pip
- Git
- Terminal or command prompt

### Clone the Repository

```bash
git clone https://github.com/nnwilliams06/QueueReady.git
cd QueueReady
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Activate the Virtual Environment

For macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows Command Prompt:

```bash
.venv\Scripts\activate.bat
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

Additional installation and operating instructions are available in the [User Manual](docs/User_Manual.md).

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

## Code Coverage

Final statement coverage was measured using pytest-cov.

| Source File | Statements | Missing Statements | Coverage |
|---|---:|---:|---:|
| app.py | 114 | 5 | 96% |
| staffing_needs.py | 3 | 0 | 100% |
| Total | 117 | 5 | 96% |

All 25 automated tests passed during coverage analysis, with a local test execution time of 0.24 seconds.

### Reproduce Code Coverage Results

Install the coverage testing dependency:

```bash
python -m pip install pytest-cov
```

Execute the coverage analysis:

```bash
python -m pytest -v --cov=app --cov=staffing_needs --cov-report=term-missing --cov-report=html
```

The generated HTML coverage report is available locally at:

```text
htmlcov/index.html
```

Statement coverage does not guarantee complete behavioral or branch coverage.

## API Performance Evaluation

Performance testing was conducted locally using 100 sequential HTTP requests per GET endpoint.

| Endpoint | Successful Requests | Average Response Time | Minimum | Maximum |
|---|---:|---:|---:|---:|
| / | 100/100 | 1.47 ms | 0.69 ms | 39.06 ms |
| /employees | 100/100 | 0.99 ms | 0.69 ms | 2.52 ms |
| /forecast | 100/100 | 1.03 ms | 0.71 ms | 2.22 ms |
| /gaps | 100/100 | 1.35 ms | 0.77 ms | 30.53 ms |
| /recommendations | 100/100 | 1.06 ms | 0.71 ms | 1.62 ms |
| /recommendations/REC001/explanation | 100/100 | 1.19 ms | 0.83 ms | 2.67 ms |

### Overall Performance Results

| Metric | Verified Result |
|---|---:|
| API endpoints benchmarked | 6 |
| Total requests | 600 |
| Successful requests | 600 |
| Failed requests | 0 |
| HTTP success rate | 100% |
| Average response time | Approximately 1.18 ms |

Performance testing was conducted using a local Flask development server and simulated workforce data.

These results demonstrate successful prototype functionality under the tested conditions and do not establish production scalability or concurrent-user capacity.

## Manual System Integration Testing

All eight implemented API endpoints were manually verified.

| Functionality | Result |
|---|---|
| Application startup | Passed |
| API health check | Passed |
| Employee profile retrieval | Passed |
| Employee skill updates | Passed |
| Staffing requirements retrieval | Passed |
| Workforce gap detection | Passed |
| AI recommendation generation | Passed |
| Recommendation explainability | Passed |
| Supervisor approval | Passed |
| Dynamic recommendation generation | Passed |
| Preservation of approved recommendations | Passed |

The application successfully generated a new Data Analysis training recommendation after Python was added to an employee's skill profile.

The previously approved Cybersecurity recommendation retained its approved status, demonstrating successful integration between employee skill management, recommendation generation, and supervisor decision management.

Additional testing information is available in the [Final Testing and Performance Report](docs/Final_Testing_and_Performance_Report.md).

## Continuous Integration and Deployment

QueueReady uses GitHub Actions to automate application testing.

The continuous integration workflow:

1. Checks out the repository.
2. Configures Python 3.11.
3. Installs project dependencies.
4. Executes the automated Pytest test suite.
5. Reports test results.

The workflow runs automatically on pushes and pull requests and supports manual execution.

### Automated Test-Environment Deployment

An extended CI/CD workflow has been implemented and submitted through pull request #4.

The proposed deployment workflow:

- Requires successful automated testing.
- Restricts deployment to the main branch.
- Starts the Flask application automatically.
- Performs smoke testing across six GET API endpoints.
- Collects deployment logs as a GitHub Actions artifact.
- Automatically terminates the application after verification.
- Restricts repository permissions.
- Enforces a deployment timeout.

### Current CI/CD Status

| Verification | Status |
|---|---|
| Existing continuous integration | Operational |
| Automated testing on branch push | Passed |
| Automated testing on pull request | Passed |
| Merge conflict verification | Passed |
| Peer review requests | Submitted |
| Peer review completion | Pending |
| Merge into main | Pending |
| Automated deployment verification | Pending |

The deployment environment is temporary and does not provide permanent production hosting.

- [GitHub Actions Results](https://github.com/nnwilliams06/QueueReady/actions)
- [CI/CD Pull Request](https://github.com/nnwilliams06/QueueReady/pull/4)

## Project Documentation

- [Documentation Index](docs/README.md)
- [Alpha MVP Definition](docs/Alpha_MVP.md)
- [AI Logic Specification](docs/AI_Logic_Specification.md)
- [AI Integration Test Plan](docs/AI_Integration_Test_Plan.md)
- [API Interface Specification](docs/API_Interface_Specification.md)
- [Technical Debt Register](docs/Technical_Debt_Register.md)
- [User Manual and Installation Guide](docs/User_Manual.md)
- [Final Testing and Performance Report](docs/Final_Testing_and_Performance_Report.md)
- [Jordan Leach Individual Contribution Report](docs/Jordan_Leach_Individual_Contributions.md)
- [Supporting Evidence Screenshots](docs/evidence/)

## Supporting Evidence

The repository contains 19 supporting screenshots documenting application functionality, automated testing, continuous integration, code coverage, and performance evaluation.

### Automated Testing and Repository Evidence

- [Initial Automated Test Results](docs/evidence/QueueReady_Automated_Test_Results.png)
- [Final Automated Test Results](docs/evidence/QueueReady_Final_Automated_Test_Results.png)
- [Final Repository Organization](docs/evidence/QueueReady_Final_Repository.png)
- [Final CI Workflow](docs/evidence/QueueReady_Final_CI_Workflow.png)
- [Post-Merge Test Results](docs/evidence/QueueReady_Post_Merge_Test_Results.png)

### Application Functionality Evidence

- [Local Application Startup](docs/evidence/QueueReady_Local_Application_Startup.png)
- [API Health Check](docs/evidence/QueueReady_API_Health_Check.png)
- [Employee Profiles](docs/evidence/QueueReady_Employee_Profiles.png)
- [Staffing Forecast](docs/evidence/QueueReady_Staffing_Forecast.png)
- [Workforce Gap Analysis](docs/evidence/QueueReady_Workforce_Gap_Analysis.png)
- [AI Recommendation](docs/evidence/QueueReady_AI_Recommendation.png)
- [AI Explanation](docs/evidence/QueueReady_AI_Explanation.png)
- [Supervisor Approval](docs/evidence/QueueReady_Supervisor_Approval.png)
- [Approved Recommendation](docs/evidence/QueueReady_Approved_Recommendation.png)
- [Employee Skill Update](docs/evidence/QueueReady_Employee_Skill_Update.png)
- [Dynamic AI Recommendations](docs/evidence/QueueReady_Dynamic_AI_Recommendations.png)

### Coverage and Performance Evidence

- [Code Coverage Results](docs/evidence/QueueReady_Code_Coverage_Results.png)
- [HTML Coverage Report](docs/evidence/QueueReady_HTML_Coverage_Report.png)
- [API Performance Benchmark](docs/evidence/QueueReady_API_Performance_Benchmark.png)

## Security and Ethical Considerations

QueueReady provides explainable recommendations and requires human review before recommendations are marked as approved.

The application is intended to support workforce development decisions rather than independently make employment decisions.

Human oversight allows supervisors to evaluate recommendations before accepting or rejecting them.

Future security and ethical improvements include:

- Supervisor authentication and authorization
- Secure employee data storage
- Recommendation fairness evaluation
- Expanded security testing
- Employee privacy protections
- Improved accountability and audit logging
- Monitoring for discriminatory recommendation outcomes

The current application does not authenticate supervisor identities and should not be used for real employment decisions without additional security, privacy, and fairness validation.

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
- Statement coverage does not establish complete branch coverage.
- Performance testing was limited to sequential local requests.
- Production scalability and concurrent-user capacity have not been established.
- Automated production deployment is not implemented.

## Future Improvements

- Integrate a persistent workforce database.
- Implement secure authentication and role-based authorization.
- Implement predictive workforce forecasting.
- Improve recommendation generation and personalization.
- Incorporate certifications and training history.
- Improve recommendation lifecycle management.
- Expand automated testing and security validation.
- Conduct concurrent-user and load testing.
- Expand branch coverage.
- Develop a complete user-facing interface.
- Implement permanent production deployment.
- Introduce application monitoring and centralized logging.
- Expand recommendation fairness and ethical impact evaluation.

## Final Project Status

- [x] Eight REST API endpoints implemented
- [x] Employee skill management implemented
- [x] Workforce gap analysis integrated
- [x] Explainable AI recommendations implemented
- [x] Supervisor review workflow implemented
- [x] Dynamic recommendation updates implemented
- [x] Supervisor decision preservation implemented
- [x] All 25 automated tests successfully passed
- [x] 96% statement coverage achieved
- [x] All eight API endpoints manually verified
- [x] 600 successful API benchmark requests completed
- [x] Continuous integration configured
- [x] API documentation completed
- [x] User manual and installation guide completed
- [x] Final testing and performance report completed
- [x] Individual contribution report completed
- [x] Supporting evidence uploaded
- [x] Technical limitations documented
- [x] Automated test-environment deployment workflow implemented
- [x] CI/CD pull request submitted
- [x] Peer review requests submitted
- [ ] CI/CD peer review completed
- [ ] CI/CD workflow merged into main
- [ ] Automated deployment verified
- [ ] Final deployment evidence uploaded

## Final Project Summary

QueueReady demonstrates the integration of workforce management, REST API development, rule-based recommendation logic, explainable decision support, supervisor oversight, automated testing, and collaborative software engineering.

The final application achieved:

- Eight implemented REST API endpoints
- 25 successful automated tests
- 100% automated test pass rate
- 150% increase in automated test count
- 96% statement coverage
- 600 successful local API benchmark requests
- 100% benchmark HTTP success rate
- Approximately 1.18 ms average local API response time
- 19 supporting evidence screenshots

These results demonstrate measurable improvements in application functionality, automated testing, technical documentation, and prototype reliability under the tested conditions.

## Academic Project

QueueReady was developed as a collaborative software engineering project at the University of Maryland Global Campus (UMGC) for CMSC 495.

The project demonstrates software architecture, API development, AI-assisted decision support, automated testing, continuous integration, deployment workflow development, technical documentation, and collaborative software development.
