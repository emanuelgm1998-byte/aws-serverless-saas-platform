# Commercial profile contracts

All profiles share one future implementation and mandatory authorization, role checks and tenant isolation.

| Capability | Starter | Professional | Enterprise |
| --- | --- | --- | --- |
| Cognito, HTTP API, Lambda, DynamoDB | Required | Required | Required |
| Private frontend + CloudFront | Required | Required | Required |
| Tenant administrators and members | Required | Required | Required |
| Logs, alarms, concurrency limits | Baseline | Extended | Extended |
| EventBridge, SQS, outbox and worker | Disabled | Enabled | Enabled |
| Separate deployment identities | Required for cloud operations | Required | Required |
| Custom domain | Explicit selection | Explicit selection | Explicit selection |
| WAF and PITR | Explicit supported selection | Explicit supported selection | Explicit supported selection |
| Multiple environment configurations | Separate files/states | Separate files/states | Governance guidance |

Step Functions is an extension proposal and is not included in this architecture edition. Selecting Enterprise does not automatically enable additional billed services. Final commercial differentiation must be backed by implemented functionality and measured operating costs.
