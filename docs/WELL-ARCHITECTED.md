# AWS Well-Architected alignment

| Pillar | Architectural control | Evidence still required |
| --- | --- | --- |
| Operational excellence | Versioned contracts, structured logs and reviewed changes | Executable runbooks and recovery exercise |
| Security | Private S3, verified identity, canonical membership and scoped roles | Negative authorization tests and IAM review |
| Reliability | Conditional writes, outbox, idempotency and DLQs | Fault injection, replay and restore tests |
| Performance efficiency | On-demand data, bounded queries and independently sized functions | Load tests and partition measurements |
| Cost optimization | Optional resources, limits and retention | Regional workload estimates and runtime measurements |
| Sustainability | Managed scaling, efficient payloads and lifecycle retention | Measured utilization and storage lifecycle validation |

This is an architectural alignment assessment. AWS certification or a completed Well-Architected review is not asserted.
