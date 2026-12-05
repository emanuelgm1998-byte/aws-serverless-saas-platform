# Security

The architecture requires verified Cognito access tokens, backend-owned memberships, explicit roles, private S3 with OAC, scoped IAM and protected Terraform state. See the [threat model](architecture/threat-model/README.md) and [data access contract](docs/DATA-MODEL.md).

The architecture edition executes local documentation checks and packaging only. Cloud credentials, state, plans and personal configurations are excluded. No cloud deployment entry point is included in this edition. The future implementation must prove Development Mode enforcement before release.

Commercial product acceptance requires negative tenant isolation tests, dependency and secret scans, infrastructure scans, authorization review and AWS integration verification in a separately authorized account.
