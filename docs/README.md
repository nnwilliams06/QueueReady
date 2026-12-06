# QueueReady — Project Documentation

## Overview

This directory contains the technical documentation for the QueueReady workforce readiness and AI training recommendation system.

The documentation supports the CMSC 495 Final Project Portfolio and describes the application architecture, API functionality, recommendation logic, automated testing, performance evaluation, deployment workflow, individual contributions, and remaining technical debt.

## Documentation Index

| Document | Description |
|---|---|
| [API Interface Specification](API_Interface_Specification.md) | Documents all eight REST API endpoints, request formats, responses, and validation requirements. |
| [AI Logic Specification](AI_Logic_Specification.md) | Describes workforce gap analysis, transferable skill evaluation, recommendation generation, and supervisor oversight. |
| [AI Integration Test Plan](AI_Integration_Test_Plan.md) | Documents integration test scenarios, verified results, and remaining testing limitations. |
| [Technical Debt Register](Technical_Debt_Register.md) | Identifies completed improvements, remaining technical debt, risks, and future mitigation strategies. |
| [Alpha MVP](Alpha_MVP.md) | Preserves documentation from the original Alpha release for historical reference. |
| [User Manual](User_Manual.md) | Provides installation instructions, application operation, API usage examples, and troubleshooting guidance. |
| [Final Testing and Performance Report](Final_Testing_and_Performance_Report.md) | Documents automated testing, statement coverage, manual integration testing, and API performance benchmarks. |
| [Jordan Leach Individual Contribution Report](Jordan_Leach_Individual_Contributions.md) | Documents individual development, testing, documentation, repository management, and professional development contributions. |
| [Supporting Evidence](evidence/) | Contains screenshots demonstrating application functionality, automated testing, continuous integration, code coverage, and performance results. |

## Final Implementation Summary

- Eight REST API endpoints
- Employee profile retrieval
- Employee skill management
- Integrated workforce gap analysis
- Predefined staffing requirements
- Rule-based AI training recommendations
- Transferable skill evaluation
- Recommendation explainability
- Supervisor approval and rejection
- Dynamic recommendation updates
- Supervisor decision preservation
- Input validation and error handling
- Automated testing through GitHub Actions
- Automated test-environment deployment workflow submitted for review

## Testing and Verification

### Automated Testing

| Metric | Result |
|---|---:|
| Initial automated tests | 10 |
| Final automated tests | 25 |
| Passed tests | 25 |
| Failed tests | 0 |
| Success rate | 100% |
| Increase in automated test count | 150% |
| Recorded CI test execution time | 0.11 seconds |
| Local coverage-enabled test execution time | 0.24 seconds |
| API endpoints manually verified | 8 |
| Verification date | December 6, 2026 |

### Code Coverage

| Source File | Statements | Missing Statements | Coverage |
|---|---:|---:|---:|
| app.py | 114 | 5 | 96% |
| staffing_needs.py | 3 | 0 | 100% |
| Total | 117 | 5 | 96% |

Coverage was measured using pytest-cov and represents statement coverage rather than complete branch or behavioral coverage.

### API Performance

| Metric | Result |
|---|---:|
| API endpoints benchmarked | 6 |
| Requests per endpoint | 100 |
| Total requests | 600 |
| Successful requests | 600 |
| Failed requests | 0 |
| HTTP success rate | 100% |
| Average local response time | Approximately 1.18 ms |

Performance testing was conducted using sequential HTTP requests against a local Flask development server with simulated workforce data.

These results do not establish production scalability or concurrent-user capacity.

## Continuous Integration and Deployment

QueueReady uses GitHub Actions to automate application testing.

The extended CI/CD workflow introduces automated application startup, API smoke testing, deployment log collection, and application process cleanup within a temporary test environment.

Deployment verification is restricted to the main branch and depends on successful automated testing.

### Current Pipeline Status

| Activity | Status |
|---|---|
| Continuous integration | Operational |
| Automated test suite | Passed |
| Extended CI/CD workflow | Implemented on development branch |
| CI/CD pull request | Submitted |
| Pre-merge automated testing | Passed |
| Peer review requests | Submitted |
| Peer review completion | Pending |
| Merge into main | Pending |
| Automated deployment verification | Pending |
| Production deployment | Not implemented |

### Pipeline Resources

- [GitHub Actions Results](https://github.com/nnwilliams06/QueueReady/actions)
- [CI/CD Pull Request #4](https://github.com/nnwilliams06/QueueReady/pull/4)
- [Workflow Configuration](../.github/workflows/python-tests.yml)

The automated deployment workflow uses a temporary GitHub Actions environment rather than permanent production hosting.

## Supporting Evidence

The evidence directory contains 19 verified uploaded screenshots.

### Automated Testing and Repository Evidence

- [Initial Automated Test Results](evidence/QueueReady_Automated_Test_Results.png)
- [Final Automated Test Results](evidence/QueueReady_Final_Automated_Test_Results.png)
- [Final Repository Organization](evidence/QueueReady_Final_Repository.png)
- [Final CI Workflow](evidence/QueueReady_Final_CI_Workflow.png)
- [Post-Merge Test Results](evidence/QueueReady_Post_Merge_Test_Results.png)

### Application Functionality Evidence

- [Local Application Startup](evidence/QueueReady_Local_Application_Startup.png)
- [API Health Check](evidence/QueueReady_API_Health_Check.png)
- [Employee Profiles](evidence/QueueReady_Employee_Profiles.png)
- [Staffing Forecast](evidence/QueueReady_Staffing_Forecast.png)
- [Workforce Gap Analysis](evidence/QueueReady_Workforce_Gap_Analysis.png)
- [AI Recommendation](evidence/QueueReady_AI_Recommendation.png)
- [AI Explanation](evidence/QueueReady_AI_Explanation.png)
- [Supervisor Approval](evidence/QueueReady_Supervisor_Approval.png)
- [Approved Recommendation](evidence/QueueReady_Approved_Recommendation.png)
- [Employee Skill Update](evidence/QueueReady_Employee_Skill_Update.png)
- [Dynamic AI Recommendations](evidence/QueueReady_Dynamic_AI_Recommendations.png)

### Coverage and Performance Evidence

- [Code Coverage Results](evidence/QueueReady_Code_Coverage_Results.png)
- [HTML Coverage Report](evidence/QueueReady_HTML_Coverage_Report.png)
- [API Performance Benchmark](evidence/QueueReady_API_Performance_Benchmark.png)

Additional peer review and deployment verification evidence will be added following completion of the CI/CD pull request.

## Security and Ethical Considerations

QueueReady supports explainable workforce recommendations and supervisor oversight.

The application is designed to support human decision-making rather than independently make employment decisions.

Current limitations include:

- Simulated employee information
- In-memory data storage
- Missing production authentication and authorization
- Rule-based recommendation logic
- Predefined staffing requirements
- Limited fairness and security validation
- No permanent production deployment

Additional security, privacy, and ethical validation is required before the application can be used in a real workforce management environment.

## Additional Resources

- [Main Project README](../README.md)
- [Application Source Code](../app.py)
- [Staffing Requirements](../staffing_needs.py)
- [Automated Test Suite](../tests/test_app.py)
- [Application Dependencies](../requirements.txt)
- [GitHub Actions Workflows](../.github/workflows/)
- [Project Repository](https://github.com/nnwilliams06/QueueReady)

## Documentation Maintenance

Documentation should be updated whenever application functionality, API interfaces, recommendation logic, testing requirements, or deployment procedures change.

Historical Alpha documentation is retained to demonstrate project development and progression.

Current implementation limitations are documented in the Technical Debt Register.

Testing and deployment claims should be supported by verified results and corresponding evidence.

## Project Team

| Team Member | Role |
|---|---|
| Porsha | Lead Architect |
| Natasha | Integration Lead |
| Jordan Leach | Interface Designer |

## Academic Information

University of Maryland Global Campus

CMSC 495 — Final Project Portfolio

December 2026
