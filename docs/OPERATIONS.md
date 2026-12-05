# Operational design

## Telemetry

Log JSON with correlation ID, operation, duration and safe error code. Exclude Authorization headers, tokens, personal payloads and raw exception details. Record API latency and errors, Lambda errors/throttles/duration, DynamoDB throttles, SQS oldest-message age and DLQ depth. Keep tenant identifiers out of unbounded metric dimensions.

## Events

Separate EventBridge delivery failures from queue processing failures. Retry transient publication errors and partial failures. Use ReportBatchItemFailures for SQS consumers. Set queue visibility to at least six times function timeout plus batching window as a baseline. Track idempotency ownership, expiry and completion atomically. Replaying a DLQ message requires tenant status, job ownership and schema checks.

## Recovery

Lambda rollback selects a previously verified version through an alias. Frontend recovery publishes the previous immutable artifact and compatible runtime configuration. Database changes may be incompatible with older code. Data recovery requires backup/PITR availability, a new table, reconciliation and an approved cutover. Infrastructure recovery requires fresh state inspection and a reviewed plan.

## Costs and capacity

Set bounded request bodies, page sizes, concurrency, jobs per tenant and log retention. Treat service throttles as best effort. Monitor hot partitions and queue age. Avoid automated retry loops without backoff and attempt limits. A tenant suspension policy must define queued-job handling and data retention.
