# Lab 06 | Onboarding readiness validation in PowerShell

**Status:** Offline sample provided; run it locally to capture your own evidence.

## Objective
Reduce manual review effort by validating proposed privileged-account onboarding data before it is sent for authorization. This example intentionally never connects to CyberArk.

## Exercise
1. Review [sample inventory](../sample-data/onboarding-inventory.csv) and identify missing fields, unsupported platforms and duplicate target/account pairs.
2. Run [the PowerShell script](../automation/Test-OnboardingReadiness.ps1) using the [usage guide](../automation/README.md).
3. Inspect the readiness CSV and compare it to the [expected report](../sample-data/expected-readiness-report.csv).
4. Correct a copy of the fictional inventory and rerun to demonstrate that corrected items pass validation.
5. Describe how a production design would require approved account authorization, least-privilege API identity, change controls, protected data handling and review before any actual onboarding.

## Acceptance criteria
- All rows produce a review result; duplicates are flagged.
- Missing mandatory metadata and unsupported fictional platform names are identified.
- No network requests, credential access or account changes occur.
- A reviewer can resolve flagged rows and rerun.

## Evidence to add
Your own terminal screenshot using fictional data and a generated readiness CSV. Do not mark the demo executed until you have run it.
