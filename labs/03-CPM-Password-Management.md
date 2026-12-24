# Lab 03 | CPM password management and troubleshooting

**Status:** Planned lab.

## Objective
Understand credential verification, change and reconciliation workflows and document safe diagnostic steps.

## Prerequisites
A dedicated test account that is authorized for management, an approved platform policy, recovery controls and a defined test window.

## Exercise
1. Confirm the account is correctly mapped to its platform and its owner has approved credential-management testing.
2. Record expected policy behavior and success criteria for verification, change and reconciliation as appropriate for the lab.
3. Perform approved tests with vendor-supported procedures. Verify the observed result without revealing passwords.
4. For a controlled failure example, document the error category and trace relevant health, platform mapping, target reachability, authorization and dependencies. Use synthetic or redacted records.
5. Identify the root cause before remediation. Re-test the approved operation and verify that dependent services are unaffected.
6. Capture a troubleshooting record with impact, evidence, corrective action and prevention.

## Acceptance criteria
- Every approved test records expected versus observed results.
- No forced rotation or reconciliation takes place outside change controls.
- Root cause is evidence-based rather than assumed.
- No secrets appear in screenshots or logs.

## Evidence to add
Sanitized operational history, incident timeline and [RCA form](../templates/Incident-RCA.md).
