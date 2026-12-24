# Lab 04 | Privileged session management

**Status:** Planned lab.

## Objective
Demonstrate policy-controlled privileged sessions, authorized target access and reviewable session evidence.

## Prerequisites
Dedicated test user, approved account and target; appropriate connection policy, recording permissions and retention/privacy review.

## Exercise
1. Define the authorized user-to-resource mapping and session policy for a test Windows or Linux resource.
2. Validate expected requester access and review the session-brokering path without revealing a managed credential.
3. Initiate an approved test session through the installed PSM flow; perform a harmless authorized test task.
4. End the session and review available metadata or recording with the designated reviewer.
5. Check a denial case using a test identity not permitted for that resource.
6. Document a connectivity issue: session stage, target availability, authorized configuration, evidence, remediation and retest.

## Acceptance criteria
- Authorized test user can use the intended approved connection.
- Unauthorized identity is denied as expected.
- Session metadata and review are available as configured.
- No production targets or recordings are included.

## Evidence to add
Own-lab session metadata, redacted policy view and a session-validation test record. Never upload actual recordings containing sensitive information.
