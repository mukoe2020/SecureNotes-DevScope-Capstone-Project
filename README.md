
# SecureNotes – DevSecOps Capstone Project

## Project Overview

SecureNotes is a Python-based application developed as a DevSecOps capstone project. The project focuses on integrating security practices throughout the software development and delivery lifecycle.

The objective is to build a manageable application and implement an automated DevSecOps pipeline that incorporates application testing, security analysis, containerisation, and cloud infrastructure provisioning.

Rather than introducing multiple advanced technologies at once, the project follows a phased approach to establish a functional, secure, and well-documented delivery pipeline.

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

### Secret Scanning – Gitleaks

**Tool:** Gitleaks 8.30.1

**Purpose:** Detect accidentally exposed secrets, credentials, API keys and tokens in source code and Git history.

**Scan performed:** The Gitleaks Git scan inspected 4 commits and approximately 12.71 KB of repository content.

**Result:** No leaks found.

**Status:** Passed.

## Proposed Technology Stack

| Area | Technology | Purpose |
|---|---|---|
| Programming | Python | Application development |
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

## Proposed DevSecOps Workflow

1. **Development:** Build the SecureNotes Python API and automated tests.
2. **Source Control:** Push code to GitHub using branches and pull requests.
3. **Automated Security Pipeline:** GitHub Actions runs Gitleaks, Bandit, Pytest and pip-audit.
4. **Containerisation:** Build the Docker image after the required checks pass.
5. **Container Security:** Use Trivy to scan the Docker image and review findings.
6. **Infrastructure Provisioning:** Use Terraform to provision the agreed AWS resources.
7. **Deployment and Verification:** Deploy the application, verify functionality and document results.

## Project Implementation Phases

### Phase 1 – Application Foundation
Develop the Python API, configure dependencies and implement automated tests.

### Phase 2 – CI/CD and Automated Security
Configure GitHub Actions to execute application tests and security checks automatically.

### Phase 3 – Docker and Container Security
Containerise the application and integrate Trivy for vulnerability scanning.

### Phase 4 – AWS Infrastructure and Deployment
Use Terraform to provision the agreed AWS infrastructure and deploy the application.

### Phase 5 – Documentation and Evidence
Prepare architecture diagrams, pipeline results, security findings, deployment verification and a project walkthrough.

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

The initial implementation focuses on the essential DevSecOps pipeline.

Advanced technologies such as Kubernetes, Kyverno, CodeQL, Semgrep, Checkov, OWASP ZAP, Cosign, Prometheus and Grafana are considered potential future extensions rather than mandatory first-version requirements.

## Security and Cost Considerations

- Avoid committing credentials, passwords or access keys to the repository.
- Use secure secrets management practices.
- Apply AWS budget controls before provisioning resources.
- Keep cloud infrastructure and resource usage minimal.
- Remove temporary resources when they are no longer required.



## Collaboration

This project is developed collaboratively, with contributors using GitHub branches, pull requests and code reviews to manage changes.

## Project Status

**Status:** Proposed / Initial Development

This repository will document the implementation journey from application development to a working DevSecOps pipeline and AWS deployment.

---
## Authors

This project is collaboratively developed by:

- **Memory Mukonda** – Project Contributor
- **Nora Kings** – Project Contributor

Both contributors participate in the development, implementation, testing and documentation of the SecureNotes DevSecOps capstone project.

**SecureNotes – Integrating Security Throughout the Software Delivery Lifecycle.**
