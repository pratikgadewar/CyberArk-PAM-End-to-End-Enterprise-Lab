# Logical architecture

![PAM reference architecture](pam-reference-architecture.png)

## Logical components

| Role | Responsibility |
| --- | --- |
| Access / identity | Authorized administrators, directory-backed identities and access controls |
| PVWA | User-facing PAM access and administration |
| Digital Vault | Protected storage and controlled access to managed credentials and related data |
| CPM | Policy-driven credential management on authorized target systems |
| PSM | Brokered privileged sessions and monitoring / recording under policy |
| CP and CCP | Credential retrieval for authorized application identities |
| Windows, Linux and databases | Fictional resources subject to the privileges and controls defined in the lab |
| DR Vault | Conceptual recovery site with monitored replication and an approved recovery plan |

## Assumptions

- The illustration is deliberately simplified. It is not a version-specific, production-ready, firewall or sizing design.
- Each installation requires approved topology, component identities and permissions, DNS/certificate decisions, capacity planning, licensing and product-version compatibility checks.
- Audit and operational records may be reviewed by authorized teams; export only synthetic or properly sanitized lab artifacts.
- HA and DR are distinct availability and recovery capabilities. Their exact topology, supported behavior and validation steps depend on the installed design and version.
- No real employer configuration is represented here.
