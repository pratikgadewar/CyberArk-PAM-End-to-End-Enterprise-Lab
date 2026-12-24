# PowerShell onboarding readiness demo

This script validates the metadata in an offline fictional inventory. It does not deploy CyberArk, call APIs, authenticate, rotate credentials or approve actual onboarding. Its platform labels are generic demonstration labels, not CyberArk platform IDs.

## Run the demo

With PowerShell 7 installed, open Terminal or PowerShell in the project directory and run:

```sh
pwsh -NoProfile -File ./automation/Test-OnboardingReadiness.ps1
```

This reads `sample-data/onboarding-inventory.csv` and writes `sample-data/readiness-report.csv`. Compare the status and issue values with [expected-readiness-report.csv](../sample-data/expected-readiness-report.csv). CSV quotation style may differ.

**Expected**: 6 rows, 2 ready and 4 requiring review. These are expected sample results, not observed test evidence.

The script was prepared for PowerShell 7; runtime execution must be verified locally (PowerShell was not available in the preparation environment).

## Extend responsibly

Add a separate non-production integration only after consulting approved vendor API documentation and reviewing identity permissions, test authorization, TLS, audit and secret handling. Do not add real credentials, tokens, employer data or production API endpoints to your public repository.
