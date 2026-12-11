# SecureNotes – DevSecOps Capstone Project

## Project Overview

SecureNotes is a Python-based application developed as a DevSecOps capstone project. The project demonstrates how security practices can be integrated throughout the software development and delivery lifecycle.

The objective is to build a manageable application and implement an automated DevSecOps pipeline incorporating application testing, security analysis, containerisation and cloud infrastructure provisioning.

The project focuses on understanding and demonstrating essential DevSecOps practices rather than building an unnecessarily complex production system.

## Project Objectives

- Develop a Python API and implement automated application tests.
- Use Git and GitHub for source control and collaborative development.
- Automate testing and security checks using GitHub Actions.
- Detect exposed secrets and common Python security issues.
- Identify vulnerable third-party dependencies.
- Containerise the application using Docker.
- Scan container images for vulnerabilities using Trivy.
- Provision AWS infrastructure using Terraform.
- Deploy and verify the application in AWS.

## Technology Stack

| Area | Technology | Purpose |
|---|---|---|
| Programming | Python 3.12 | Application development |
| API Framework | FastAPI | Build REST API endpoints |
| Database | SQLite | Store application notes |
| Source Control | Git & GitHub | Version control and collaboration |
| CI/CD | GitHub Actions | Pipeline automation |
| Secrets Detection | Gitleaks | Detect exposed credentials |
| Code Security | Bandit | Identify Python security issues |
| Testing | Pytest | Automated application testing |
| Dependency Security | pip-audit | Identify vulnerable dependencies |
| Containerisation | Docker | Package the application |
| Container Security | Trivy | Scan container images |
| Infrastructure as Code | Terraform | Define and provision infrastructure |
| Cloud Platform | AWS | Application deployment |

## Application Features

SecureNotes provides a simple REST API for managing personal notes.

Implemented functionality includes:

- Create a note.
- Retrieve all notes.
- Retrieve an individual note.
- Update an existing note.
- Delete a note.
- Validate note titles and content.
- Store notes in an SQLite database.

SQL queries use parameterised inputs to help protect against SQL injection.

## DevSecOps Workflow

1. **Development:** Build the SecureNotes Python API and automated tests.
2. **Source Control:** Manage code using Git branches and GitHub.
3. **Automated Security Pipeline:** GitHub Actions runs Bandit, pip-audit and Gitleaks.
4. **Application Testing:** Pytest runs automated application tests.
5. **Containerisation:** Docker builds the SecureNotes application image.
6. **Container Security:** Trivy scans the Docker image for HIGH and CRITICAL vulnerabilities.
7. **Infrastructure Provisioning:** Terraform will provision the agreed AWS resources.
8. **Deployment and Verification:** Deploy the application and verify its functionality in AWS.

## Security Scanning Results

The following tools have been integrated into the project:

| Tool | Purpose | Result |
|---|---|---|
| Bandit | Python code security analysis | No issues identified in the application scan |
| pip-audit | Dependency vulnerability scanning | No known vulnerabilities found in the latest check |
| Gitleaks | Exposed secret detection | No leaks found in the local repository scan |
| Trivy | Docker image vulnerability scanning | Integrated into GitHub Actions; findings are reported for review |

### Findings and Limitations

**Bandit:** Scanned the application code and identified no issues.

**pip-audit:** Initially identified vulnerable dependencies in the Python 3.10 environment. The development environment and GitHub Actions workflow were upgraded to Python 3.12. A subsequent dependency audit reported no known vulnerabilities.

**Gitleaks:** The local repository scan covered four commits and approximately 12.71 KB of content. No exposed secrets were detected.

**Trivy:** Integrated into the automated pipeline to scan operating system and library vulnerabilities at HIGH and CRITICAL severity. The current configuration ignores vulnerabilities without available fixes and uses an exit code of 0, meaning findings do not automatically fail the pipeline. Findings still require review.

## Automated CI/CD Pipeline

GitHub Actions automates the project's security and testing workflow.

The pipeline currently performs:

- Bandit Python security analysis.
- pip-audit dependency vulnerability checks.
- Gitleaks secret detection.
- Pytest application tests.
- Docker image build.
- Trivy container vulnerability scanning.

The latest recorded GitHub Actions run completed successfully.

A successful pipeline run confirms that the configured workflow completed. It does not necessarily mean that every security scan found zero vulnerabilities.

## Project Implementation Status

### Phase 1 – Application Foundation
**Status: Completed**

- Developed the Python FastAPI application.
- Implemented CRUD operations.
- Integrated SQLite database storage.
- Added input validation.
- Implemented automated application tests.

### Phase 2 – CI/CD and Automated Security
**Status: Completed**

- Configured GitHub Actions.
- Integrated Bandit, pip-audit and Gitleaks.
- Integrated Pytest into the pipeline.
- Verified successful pipeline execution.

### Phase 3 – Docker and Container Security
**Status: Implemented**

- Created a Dockerfile.
- Built the SecureNotes Docker image.
- Ran and tested the application inside a container.
- Integrated Trivy image scanning into GitHub Actions.

### Phase 4 – AWS Infrastructure and Deployment
**Status: Pending**

- Define AWS infrastructure using Terraform.
- Provision the required cloud resources.
- Deploy and verify the application.
- Apply budget and resource-cleanup controls.

### Phase 5 – Documentation and Evidence
**Status: In Progress**

- Document implementation decisions.
- Capture pipeline and security scan results.
- Prepare architecture diagrams.
- Document deployment and verification.
- Prepare a project walkthrough.

## Expected Deliverables

- Functional Python API.
- Automated application tests.
- GitHub Actions CI/CD workflow.
- Integrated security scanning tools.
- Docker container image.
- Trivy vulnerability scan results.
- Terraform infrastructure configuration.
- Verified AWS deployment.
- Technical documentation and project evidence.

## Project Scope

The implementation focuses on demonstrating the essential DevSecOps pipeline.

Advanced technologies such as Kubernetes, Kyverno, CodeQL, Semgrep, Checkov, OWASP ZAP, Cosign, Prometheus and Grafana are considered potential future extensions rather than mandatory first-version requirements.

## Security and Cost Considerations

- Avoid committing credentials, passwords or access keys to the repository.
- Use secure secrets management practices.
- Apply AWS budget controls before provisioning resources.
- Keep cloud infrastructure and resource usage minimal.
- Remove temporary resources when they are no longer required.

## Collaboration

This project is developed collaboratively, with contributors using GitHub branches, pull requests and code reviews to manage changes.

## Authors

This project is collaboratively developed by:

- **Memory Mukonda** – Project Contributor
- **Nora Kings** – Project Contributor

Both contributors participate in the development, implementation, testing and documentation of the SecureNotes DevSecOps capstone project.

---

**SecureNotes – Integrating Security Throughout the Software Delivery Lifecycle.**
