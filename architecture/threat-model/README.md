# Threat model

## Assets and boundaries

Protected assets are tenant records, membership, job results, tokens, Terraform state, approved plans and artifacts. Trust boundaries separate browser, identity provider, gateway, application authorization, data repositories, event producers and delivery operators.

| Threat | Required control | Acceptance evidence |
| --- | --- | --- |
| Tenant ID tampering | Canonical membership + resource ownership | Foreign tenant read, write and delete denied |
| Privilege escalation | Backend-owned roles, administrative permission checks | Member cannot create admins or invoke lifecycle operations |
| Revocation race | Transactional checks on sensitive writes | Revoked membership cannot commit a protected mutation |
| Cursor tampering | Validate continuation key against authorized tenant and index | Foreign PK, SK and index cursor rejected |
| Forged identity | Gateway signature and claim validation, access token use | Expired, wrong issuer/client and ID tokens rejected |
| Event forgery or replay | Producer IAM, schema and job ownership, idempotency | Forged tenant and duplicate events have no side effect |
| Dual-write loss | Outbox atomicity, retries, pending-event reconciliation | Crash between commit and publication recovers |
| Origin bypass | Explicit WAF scope, independent gateway controls | Direct origin has authentication and throttling |
| Private response caching | Disabled API caching | Authenticated response never served across sessions |
| SPA masks API failure | Static navigation rewrite only | API 401/403/404/500 retain status |
| State compromise | Encryption, scoped access and versioning | Policy tests and recovery exercise |
| Supply-chain compromise | Locked dependencies, verified hashes and scanner gates | SBOM, scanner evidence and reproducible package |
| Cost abuse | Request and tenant limits, concurrency, retention, alerts | Limit and queue saturation tests |

## Residual risks

A compromised shared Lambda execution role can access data across tenants within its IAM scope. Application isolation depends on reviewed repository entry points. Service throttles are best effort. JWT revocation and authorization caching need an explicit latency policy. Optional edge WAF leaves the direct HTTP API origin accessible. Cloud quotas, eventual consistency and service behavior require live AWS acceptance.

## Security reporting

Report a suspected issue privately to the repository owner through an existing trusted contact channel. Keep tokens, personal data and tenant records out of public issues. Disclosure handling and commercial support terms remain owner decisions.
