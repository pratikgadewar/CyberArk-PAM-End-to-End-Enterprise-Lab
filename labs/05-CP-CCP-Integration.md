# Lab 05 | Application credential management (CP / CCP)

**Status:** Planned lab.

## Objective
Design an authorized application credential retrieval workflow without hardcoding or publishing credentials.

## Prerequisites
A licensed test setup, dedicated application identity, approved fictional credential, suitable application authentication configuration, test client and secure handling policy.

## Exercise
1. Choose a fictional test application and define its credential dependency, owner, permitted resource and access scope.
2. Compare local Credential Provider and Central Credential Provider use cases at the conceptual level; choose an approved, supported method.
3. Document the application identity, least-privilege authorization, certificate/trust assumptions where applicable, logging and error handling.
4. With approved lab instructions, test authorized retrieval and immediately handle the result in memory; never print it.
5. Perform a denied-access test with an unapproved identity.
6. Review how credential rotation affects application retrieval and how failure should be escalated.

## Acceptance criteria
- The authorized test application obtains its designated credential without exposing it in console or logs.
- The unauthorized test identity is denied.
- Error handling and dependency ownership are documented.
- Evidence contains result status only; no response bodies carrying secrets.

## Evidence to add
Fictional integration sequence, redacted application authorization, test outcomes.
