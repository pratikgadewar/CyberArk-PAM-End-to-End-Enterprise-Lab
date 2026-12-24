# Lab 02 | Safes, platforms and privileged account lifecycle

**Status:** Planned lab.

## Objective
Demonstrate least-privilege administration of managed identities from onboarding to offboarding.

## Prerequisites
Authorized lab, fictional target accounts, approved Safe ownership model, environment-appropriate platforms, and clearly separated administrator, reviewer and consumer roles.

## Exercise
1. Design separate example Safes for Windows, Linux and database test workloads; assign a fictional owner to each.
2. Map requester, approver, Safe administrator, account consumer and auditor responsibilities. Define the minimum needed permissions and prohibited operations per role.
3. Review a fictional inventory and confirm owner, platform, target, authorization and duplicate checks.
4. Use the supported onboarding method in the authorized lab; verify that an approved consumer can access the intended resource and an unrelated consumer cannot.
5. Document modification and offboarding requirements, including dependencies, approval, ownership transfer/revocation and audit trail.
6. Record policy exceptions and how they are reviewed.

## Acceptance criteria
- Approved account has a defined owner, Safe and platform.
- Authorized role passes an access test; unauthorized test role is denied.
- Offboarding test has evidence of appropriate revocation and follow-up.
- No credentials or private host details appear in public records.

## Evidence to add
Redacted Safe membership, account metadata, approval and access-review checklist.
