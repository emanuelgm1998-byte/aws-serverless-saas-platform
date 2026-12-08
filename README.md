![AWS Serverless SaaS Platform, Architecture Series 04/07, with a gold griffin](assets/banner.png)

# AWS Serverless SaaS Platform

**Build Without Servers. Scale With Demand.**

Target version 1.0.0 · Architecture V3 · Series 04/07 · [Español](README.es.md)

A serverless SaaS architecture for authenticated APIs, tenant workspaces and background jobs in the buyer's AWS account. The design brings together private frontend delivery, Cognito identity and tenant-scoped data access. Five stack contracts separate shared infrastructure, persistent identity and data, application services and edge delivery.

This release contains the architecture specification, editable diagrams, configuration contracts and local validation tools. Terraform resources, the reference application and the product CLI remain pending implementation. [Delivery status](IMPLEMENTATION-STATUS.md)

## Business use

SaaS teams often assemble authentication, tenant permissions, data storage and background processing separately. Platform owners can use this design to establish a common access boundary, review resource ownership and define recovery procedures before building the application. The buyer retains control of the AWS account, environment, data and costs.

## Architecture

![High-level AWS architecture with private frontend delivery, authenticated API and tenant-scoped data](architecture/diagrams/high-level.png)

CloudFront serves the frontend from private S3 through Origin Access Control and routes API requests to API Gateway. Cognito issues access tokens through a separate identity flow. Lambda verifies tenant membership, role and resource ownership before accessing DynamoDB. The event-enabled profiles add EventBridge, SQS, workers and dead-letter queues.

[14 architecture diagrams](architecture/diagrams/README.md) · [Architecture decisions](ARCHITECTURE-DECISIONS.md) · [Threat model](architecture/threat-model/README.md)

## Capabilities

The architecture specifies the following controls and application responsibilities.

- **Private delivery.** S3 Block Public Access, CloudFront OAC, HTTPS, security headers and optional custom domains. SPA routing preserves API errors, and authenticated API caching is disabled.
- **Identity and tenant isolation.** Cognito Authorization Code with PKCE, verified access tokens and backend-owned memberships. Pool tenants share infrastructure, with permission and resource ownership checks on every operation.
- **Data access.** DynamoDB partition keys scoped to tenants, bounded queries, validated pagination and optimistic versions. Sensitive writes require transactional authorization checks.
- **Event processing.** A transactional outbox, EventBridge routing, SQS buffering and idempotent worker transitions. Delivery and processing failures have separate recovery paths.
- **Operations and delivery.** Independent Lambda roles, versions, aliases and concurrency limits. CloudWatch telemetry, retention and budget notifications accompany five separately owned stack contracts and reviewed future deployment.

The target application uses React, TypeScript and Vite with Python Lambda handlers. Its workspace covers login, tenant selection, resource CRUD, membership administration and job status. The planned local sandbox uses separate test identity and data adapters. [Application and local design](architecture/ARCHITECTURE.md) · [Data model](docs/DATA-MODEL.md) · [Stack contracts](docs/STACK-CONTRACTS.md)

## Profiles and integration

| Profile | Defined scope | Intended use |
| --- | --- | --- |
| Starter | Authenticated API, tenant CRUD, private frontend and baseline monitoring | Initial SaaS application with a small footprint |
| Professional | Starter plus events, queues, workers and extended operations | SaaS teams with asynchronous workloads |
| Enterprise | Shared core, environment governance and explicitly selected controls | Multiple controlled environments |

All profile examples start in Development Mode with tenant isolation and authorization required. WAF and point-in-time recovery default to disabled. Custom domains and customer-managed KMS require explicit configuration during implementation. The product is designed to operate independently, with shared-resource ownership contracts for future portfolio integration. [Configuration and ownership](docs/CONFIGURATION.md) · [Profile contracts](docs/PROFILES.md) · [Costs](COST-ESTIMATION.md)

## Quick start

From the repository root, use Python 3.10 or later to validate the architecture files and generate the source package.

**PowerShell**

```powershell
python .\scripts\validate.py
python .\scripts\package.py
```

**Bash**

```bash
python3 scripts/validate.py
python3 scripts/package.py
```

The package command writes the architecture ZIP, per-file manifest and SHA-256 checksum. Windows execution has been checked locally. Linux-native execution remains untested. [Full quick start and contract tests](QUICKSTART.md) · [Compatibility](COMPATIBILITY.md) · [Future buyer deployment](docs/DEPLOYMENT.md)

## Repository map

| Path | Purpose |
| --- | --- |
| [architecture](architecture/) | Architecture specification, fourteen editable diagrams and threat model |
| [config](config/) | Draft configuration schema and YAML example |
| [profiles](profiles/) | Starter, Professional and Enterprise input contracts |
| [contracts](contracts/) | Versioned background-job event schema |
| [docs](docs/) | Data model, stack ownership, operations and deployment design |
| [scripts](scripts/) | Local architecture validation and deterministic ZIP packaging |
| [tests](tests/) | Configuration invariants and event-schema acceptance checks |

## Security and assurance

The design requires verified identity, canonical memberships and tenant-specific resource access in every profile. Platform administration and tenant administration have distinct responsibilities. The API origin retains independent authentication and throttling, and optional CloudFront WAF has an explicitly documented coverage boundary. [Controls](SECURITY.md) · [Tenant authorization flow](architecture/diagrams/authorization.svg) · [AWS Well-Architected alignment](docs/WELL-ARCHITECTED.md)

Bounded queries, concurrency limits, outbox publication and idempotency address scaling and retry behavior. Hot tenants and shared service quotas require load testing. Lambda versions, frontend artifacts, infrastructure state and data recovery have separate procedures. The cost model defines three workload scenarios, with regional prices and numeric estimates pending verification. [Operational trade-offs](docs/OPERATIONS.md) · [Cost methodology](COST-ESTIMATION.md)

The recorded local run passed **eight contract tests**, repeated after extraction in a fresh virtual environment. Architecture validation reported **zero errors**, all **73 manifest entries** matched their hashes, and two equivalent ZIP builds produced the same SHA-256. These results cover the published architecture and schemas. Application isolation tests, Terraform validation, security scanners, complete product installation and live AWS integration remain pending. [Validation evidence](VALIDATION.md) · [Engineering report](FINAL-ENGINEERING-REPORT.md)

## Commercial distribution

The deterministic architecture ZIP includes documentation, editable diagrams, contracts, validation scripts and a per-file SHA-256 manifest. File order, timestamps and archive metadata are normalized. The published Architecture V3 release is available with its outer checksum. The complete commercial platform remains under engineering, and final licensing terms remain an owner decision. [Published release](https://github.com/emanuelgm1998-byte/aws-serverless-saas-platform/releases/tag/architecture-v3) · [Commercial scope](PRODUCT.md) · [License status](LICENSE)

## Author and credentials

**Emanuel Gonzalez Michea** · [GitHub](https://github.com/emanuelgm1998-byte) · [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

Select a badge to verify the credential on Credly.

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" width="126" height="126" alt="AWS Certified Developer – Associate"></a>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" width="126" height="126" alt="CompTIA Security+ ce Certification"></a>
