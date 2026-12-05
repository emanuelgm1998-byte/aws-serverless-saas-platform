# Architecture decisions

Status — accepted design, pending implementation

| Decision | Selection | Rationale and consequence |
| --- | --- | --- |
| ADR-001 | Single-region Pool | Shared operating cost. Every access path must enforce tenant isolation. Silo and Bridge require separate implementation contracts. |
| ADR-002 | HTTP API initially | JWT authorization and lower management complexity. Application owns input validation and application error bodies. Gateway errors retain service formats. |
| ADR-003 | Edge WAF opt-in | Covers CloudFront traffic. Direct API traffic has gateway and application controls. Strict WAF coverage requires a regional REST API variant or a verified origin restriction design. |
| ADR-004 | Canonical memberships | Subject comes from verified identity. Tenant context comes from backend membership, tenant status and resource ownership. |
| ADR-005 | Immutable role boundaries | Platform administrator lifecycle operations are distinct from tenant data permissions. No self-grant through user-editable identity fields. |
| ADR-006 | Transactional outbox | Job and event commit together. Publication retries and reconciliation handle transient failure. Duplicate delivery remains possible. |
| ADR-007 | Five states | Bootstrap and persistent data outlive application artifacts. Contracts pass selected identifiers instead of sharing entire remote state snapshots. |
| ADR-008 | Callback finalization | With a generated CloudFront domain, update the app client after Edge using an explicit callback input. Do not create cyclic remote-state dependencies. |
| ADR-009 | Native S3 state locking | Enable use_lockfile with a pinned compatible Terraform version. Versioned state and dedicated lock-file permissions support recovery. |
| ADR-010 | No VPC attachment by default | Reference Lambda uses managed public AWS endpoints. Add VPC only for a defined private dependency. |
| ADR-011 | Local identity excluded from cloud artifacts | Separate local entry points and artifact allowlists prevent accidental test identity activation. |
| ADR-012 | Profile-independent essential security | Starter includes tenant isolation, role checks and protection of administrative operations. |
| ADR-013 | Manual delivery activation | Development is the default. Future approval is bound to account, region, environment, source, configuration, artifacts and saved-plan digest. |
| ADR-014 | Architecture publication first | This edition publishes contracts and diagrams. Product readiness labels depend on implementation and executed acceptance tests. |

Review HTTP/REST and Terraform provider support together when fixing the implementation toolchain. Current AWS documentation describes REST JWT authorizers, while the provider resource documentation inspected during analysis enumerated Lambda and Cognito authorizer types. Avoid assuming immediate provider coverage.
