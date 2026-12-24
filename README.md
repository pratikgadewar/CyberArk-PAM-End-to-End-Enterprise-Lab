
# 🔐 End-to-End CyberArk PAM Enterprise Lab

### Enterprise Implementation | Identity Security | Automation | Operations

![CyberArk](https://img.shields.io/badge/CyberArk-PAM%20v14.2-red)
![Experience](https://img.shields.io/badge/Experience-8%2B%20Years-blue)
![Automation](https://img.shields.io/badge/Automation-PowerShell-5391FE)
![Labs](https://img.shields.io/badge/Technical%20Modules-8-purple)
![Security](https://img.shields.io/badge/Security-Privileged%20Access-green)
![Status](https://img.shields.io/badge/Project-Reference%20Lab-orange)
[![CyberArk PAM Validation](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab/actions/workflows/powershell-validation.yml/badge.svg?branch=main)](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab/actions/workflows/powershell-validation.yml)

**Author:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Location:** Pune, India  
**Experience:** 8+ Years  
**LinkedIn:** [Pratik Gadewar](https://www.linkedin.com/in/pratik-g-499b0b373/)

---

## 🎯 Project Overview

An independent enterprise CyberArk Privileged Access Management
(PAM) reference portfolio covering implementation architecture,
privileged account lifecycle management, credential security,
session management, automation, disaster recovery and governance.

The project demonstrates technical design, operational knowledge,
PowerShell automation, automated testing and structured approaches
to enterprise PAM implementation.

### Project Objectives

- Design an enterprise CyberArk PAM reference architecture.
- Understand privileged account onboarding and governance.
- Document CPM password management workflows.
- Explore PSM session management and monitoring.
- Understand application credential integration.
- Demonstrate PowerShell-based onboarding validation.
- Implement automated validation using GitHub Actions.
- Document HA/DR and upgrade readiness.
- Establish operational and audit procedures.

---

## 🗺️ Overall Enterprise Architecture

![CyberArk PAM Architecture](architecture/pam-reference-architecture.png)

📖 [View Architecture Documentation](architecture/README.md)

### Architecture Components

| Component | Purpose |
|---|---|
| Digital Vault | Secure storage of privileged credentials |
| PVWA | Web-based access and administration |
| CPM | Credential verification, change and reconciliation |
| PSM | Privileged session management and monitoring |
| CP / CCP | Application credential retrieval |
| DR Vault | Disaster recovery and business continuity |
| Active Directory | Directory integration and authentication |
| PowerShell | Operational automation and validation |

---

## 🧭 Lab Navigation & Validation Status

| Lab | Technical Module | Documentation | Validation Status |
|---|---|---|---|
| 01 | Implementation Readiness | [View Lab](labs/01-Implementation-Readiness.md) | Live pending |
| 02 | Safes and Account Lifecycle | [View Lab](labs/02-Safes-and-Account-Lifecycle.md) | Live pending |
| 03 | CPM Password Management | [View Lab](labs/03-CPM-Password-Management.md) | Live pending |
| 04 | PSM Session Management | [View Lab](labs/04-PSM-Session-Management.md) | Live pending |
| 05 | CP and CCP Integration | [View Lab](labs/05-CP-CCP-Integration.md) | Live pending |
| 06 | PowerShell Automation | [View Lab](labs/06-PowerShell-Automation.md) | ✅ Offline and CI validated |
| 07 | HA, DR and Upgrade Planning | [View Lab](labs/07-HA-DR-and-Upgrade-Planning.md) | Live pending |
| 08 | Operations and Governance | [View Lab](labs/08-Operations-and-Governance.md) | Live pending |

All eight technical modules have documented reference exercises.
Lab 06 has successfully completed offline execution and automated CI validation.

---

## 🔍 Lab 01: Implementation Readiness

### Technical Focus

- Enterprise architecture planning.
- Component prerequisites and dependencies.
- Installation readiness.
- Security and implementation considerations.
- Pre-deployment validation.

**Business Value:** Reduce implementation risks and improve deployment readiness.

📂 [View Lab 01](labs/01-Implementation-Readiness.md)

---

## 🔍 Lab 02: Safes and Account Lifecycle

### Technical Focus

- Safe creation and management.
- Privileged account onboarding.
- Safe membership and permissions.
- Role-based access control.
- Account lifecycle governance.

**Business Value:** Improve privileged account visibility and enforce least-privilege access.

📂 [View Lab 02](labs/02-Safes-and-Account-Lifecycle.md)

---

## 🔍 Lab 03: CPM Password Management

### Technical Focus

- Password verification.
- Password rotation.
- Password reconciliation.
- Platform configuration.
- Credential management troubleshooting.

**Business Value:** Reduce credential-related security risks and support controlled password management.

📂 [View Lab 03](labs/03-CPM-Password-Management.md)

---

## 🔍 Lab 04: PSM Session Management

### Technical Focus

- Privileged session management.
- Session monitoring and recording.
- Target connectivity.
- Session troubleshooting.
- Session audit considerations.

**Business Value:** Improve accountability, monitoring and control of privileged activities.

📂 [View Lab 04](labs/04-PSM-Session-Management.md)

---

## 🔍 Lab 05: CP and CCP Integration

### Technical Focus

- Application credential management.
- Credential retrieval architecture.
- Application identity and access permissions.
- Integration dependencies.
- Application credential troubleshooting.

**Business Value:** Reduce reliance on hardcoded application credentials.

📂 [View Lab 05](labs/05-CP-CCP-Integration.md)

---

## 🔍 Lab 06: PowerShell Automation

### Technical Focus

- Account inventory validation.
- Onboarding readiness checks.
- Duplicate account detection.
- Missing owner identification.
- Demo platform validation.
- Data quality and automated reporting.
- Expected versus actual results comparison.
- Continuous integration using GitHub Actions.

### Execution Results

| Test Metric | Actual Result |
|---|---|
| Total Fictional Accounts | 6 |
| Ready for Onboarding | 2 |
| Requires Review | 4 |
| Duplicate Account-Target Records | 2 |
| Missing Owner | 1 |
| Unsupported Demo Platform | 1 |
| Local PowerShell Execution | ✅ PASS |
| Expected vs Actual Results | ✅ PASS |
| GitHub Actions Validation | ✅ PASS |

**Business Value:** Reduce repetitive manual validation and improve onboarding consistency before privileged accounts are submitted for approval.

📂 [View Lab 06](labs/06-PowerShell-Automation.md)

📊 [View Execution Evidence](evidence/PowerShell-Execution-Results.md)

📄 [View Generated Validation Report](sample-data/readiness-report.csv)

---

## 🔍 Lab 07: HA, DR and Upgrade Planning

### Technical Focus

- Vault disaster recovery architecture.
- Replication and recovery readiness.
- Failover and failback planning.
- Upgrade compatibility checks.
- Post-upgrade validation.

**Business Value:** Support platform resilience, service continuity and controlled infrastructure changes.

📂 [View Lab 07](labs/07-HA-DR-and-Upgrade-Planning.md)

---

## 🔍 Lab 08: Operations and Governance

### Technical Focus

- Incident and problem management.
- Root cause analysis.
- Privileged access reviews.
- Audit documentation.
- Change management.

**Business Value:** Improve operational reliability, accountability and audit readiness.

📂 [View Lab 08](labs/08-Operations-and-Governance.md)

---

## ⚡ PowerShell Automation

This repository includes an offline PowerShell example for validating privileged account onboarding readiness.

### Automation Workflow

```mermaid
flowchart TD
    A[Sample Account Inventory] --> B[PowerShell Validation]
    B --> C{Metadata Checks}
    C -->|Valid| D[Ready for Review and Approval]
    C -->|Invalid| E[Requires Review]
    D --> F[Generate CSV Report]
    E --> F
    F --> G[Compare Expected Results]
    G --> H{Results Match?}
    H -->|Yes| I[Validation Pass]
    H -->|No| J[Validation Fail]
```

### Automation Resources

| Resource | Link |
|---|---|
| Onboarding Readiness Validation Script | [View Script](automation/Test-OnboardingReadiness.ps1) |
| Automation Documentation | [View Guide](automation/README.md) |
| Sample Account Inventory | [View Inventory](sample-data/onboarding-inventory.csv) |
| Expected Validation Report | [View Expected Report](sample-data/expected-readiness-report.csv) |
| Actual Validation Report | [View Actual Report](sample-data/readiness-report.csv) |
| Local Execution Evidence | [View Evidence](evidence/PowerShell-Execution-Results.md) |

### Execute Locally

```bash
pwsh -NoProfile -File ./automation/Test-OnboardingReadiness.ps1
```

The inventory and reports use fictional lab data.

Offline validation was successfully executed on macOS using PowerShell 7.7.1.

---

## 🚀 Continuous Integration & Automated Testing

[![CyberArk PAM Validation](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab/actions/workflows/powershell-validation.yml/badge.svg?branch=main)](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab/actions/workflows/powershell-validation.yml)

GitHub Actions automatically executes the PowerShell onboarding validation script and compares its generated report with expected results.

### CI Workflow

```mermaid
flowchart LR
    A[Git Push or Pull Request] --> B[GitHub Actions]
    B --> C[Checkout Repository]
    C --> D[Execute PowerShell]
    D --> E[Validate CSV Results]
    E --> F[Publish Workflow Status]
```

### Workflow Configuration

| Configuration | Details |
|---|---|
| CI Platform | GitHub Actions |
| Runner | Ubuntu 24.04 |
| Scripting | PowerShell |
| Result Comparison | Python |
| Trigger | Push, Pull Request and Manual Execution |
| Repository Permissions | Read-only contents |
| Initial Workflow Result | ✅ Passed |

### Key Benefits

- Automated regression validation.
- Consistent onboarding metadata checks.
- Repeatable testing across environments.
- Early detection of unexpected script behavior.
- Transparent and publicly accessible CI status.

🔗 [View Workflow Configuration](.github/workflows/powershell-validation.yml)

🔗 [View GitHub Actions Execution History](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab/actions)

---

## 📑 Operational Documentation

| Template | Purpose |
|---|---|
| [Incident RCA](templates/Incident-RCA.md) | Structured incident analysis |
| [Change Management Checklist](templates/Change-Checklist.md) | Implementation and change readiness |
| [Privileged Access Review](templates/Access-Review.csv) | Access governance and verification |
| [Lab Evidence Template](templates/Lab-Evidence.md) | Document actual lab execution and results |

---

## 🧰 Technologies & Skills

| Category | Technologies |
|---|---|
| PAM | CyberArk Vault, PVWA, CPM, PSM |
| Application Security | Credential Provider, Central Credential Provider |
| Automation | PowerShell, Python, REST API concepts |
| Continuous Integration | GitHub Actions, Automated Validation |
| Version Control | Git, GitHub |
| Identity | Active Directory, RBAC |
| Resilience | HA/DR, Replication, Failover |
| Operations | Incident Management, RCA, ITSM |
| Governance | Least Privilege, Audit, Compliance |

---

## 📊 Project Metrics

> Scope: Independent reference portfolio with six fictional account records. These results demonstrate offline automation, not production-scale CyberArk deployment.

| Metric | Count / Status |
|---|---|
| Documented Technical Modules | 8 |
| Reference Architecture | ✅ Available |
| Onboarding Validation Script | ✅ Available |
| Operational Templates | 4 |
| Fictional Accounts Validated | 6 |
| Accounts Ready | 2 |
| Accounts Requiring Review | 4 |
| Local PowerShell Validation | ✅ PASS |
| Automated CI Validation | ✅ PASS |
| Live CyberArk Lab Execution | Pending |

---

## 🏢 Enterprise Use Cases

| Technical Area | Enterprise Application |
|---|---|
| Implementation | Standardized PAM deployment planning |
| Safes and Accounts | Controlled privileged access |
| CPM | Credential lifecycle management |
| PSM | Secure session monitoring |
| CP / CCP | Application credential security |
| Automation | Efficient account onboarding validation |
| Continuous Integration | Automated script quality checks |
| HA/DR | Business continuity and recovery planning |
| Governance | Access reviews and audit readiness |

---

## 📸 Lab Execution & Evidence

### Completed Evidence

- ✅ Local PowerShell execution.
- ✅ Generated CSV validation report.
- ✅ Expected versus actual validation results.
- ✅ GitHub Actions workflow execution.
- ✅ Live CI status badge.

| Evidence | Status |
|---|---|
| [PowerShell Execution Results](evidence/PowerShell-Execution-Results.md) | ✅ Available |
| [Actual Readiness Report](sample-data/readiness-report.csv) | ✅ Available |
| [Expected Readiness Report](sample-data/expected-readiness-report.csv) | ✅ Available |
| [GitHub Actions Workflow](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab/actions) | ✅ Available |

### Planned Evidence

- Authorized CyberArk lab configuration screenshots.
- Live integration test results.
- Sanitized diagnostic logs.
- Technical demonstration GIFs.
- Additional lab completion reports.

---

## 🔗 Related Technical Projects

### CyberArk Troubleshooting & RCA Handbook

[View Repository](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)

Component-specific troubleshooting runbooks, fictional incident scenarios and operational documentation.

### CyberArk REST API & PowerShell Automation

[View Repository](https://github.com/pratikgadewar/CyberArk-PAM-REST-API-PowerShell-Automation)

Offline mock API workflows, account onboarding validation, metadata management and integration testing.

---

## 🔜 Development Roadmap

- [x] Enterprise PAM reference architecture.
- [x] Eight documented technical modules.
- [x] Offline onboarding validation script.
- [x] Operational and governance templates.
- [x] PowerShell runtime validation (offline).
- [x] Expected versus actual results validation.
- [x] GitHub Actions automated testing.
- [x] Live CI workflow status badge.
- [ ] Authorized live CyberArk lab screenshots and evidence.
- [ ] Technical demonstration GIFs.
- [ ] CyberArk Privilege Cloud reference project.

---

## 🔒 Security & Project Scope

This is an independent educational and professional reference portfolio using conceptual architecture, documented reference exercises and fictional sample data.

It does not contain confidential employer information, production credentials or customer infrastructure details.

Offline automation and CI validation have been completed successfully. Live CyberArk deployment and integration testing remain pending.

All operational activities must follow authorized, version-specific vendor documentation and approved organizational security procedures.

---

## 👨‍💻 Author

**Pratik Gadewar**

CyberArk PAM Consultant | IAM Engineer | Identity Security

8+ Years of Professional Experience

🌍 Open to International Opportunities | Remote | Relocation

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Pratik%20Gadewar-0077B5?logo=linkedin)](https://www.linkedin.com/in/pratik-g-499b0b373/)

[![GitHub](https://img.shields.io/badge/GitHub-pratikgadewar-181717?logo=github)](https://github.com/pratikgadewar)

[![Email](https://img.shields.io/badge/Email-Contact%20Me-D14836?logo=gmail)](mailto:pratikgadewar16@gmail.com)

📧 **Email:** [pratikgadewar16@gmail.com](mailto:pratikgadewar16@gmail.com)
