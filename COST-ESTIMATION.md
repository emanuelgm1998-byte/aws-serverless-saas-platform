# Cost model

Architecture estimate methodology · 2026-12-05 · candidate region us-east-1 · USD

Numeric service prices and monthly totals remain pending verification against a fixed implementation and current regional rate cards. This edition supplies workload assumptions for that calculation.

| Monthly input | Low | Medium | High |
| --- | --- | --- | --- |
| Active tenants | 10 | 100 | 1,000 |
| Active users | 100 | 1,000 | 10,000 |
| API requests | 100,000 | 1,000,000 | 10,000,000 |
| Mean Lambda duration | 200 ms | 200 ms | 200 ms |
| Lambda memory | 512 MB | 512 MB | 512 MB |
| Base API Lambda GB-seconds | 10,000 | 100,000 | 1,000,000 |
| DynamoDB storage | 1 GB | 10 GB | 100 GB |
| CloudFront data transfer | 10 GB | 100 GB | 1,000 GB |
| Jobs as share of requests | 1% | 1% | 1% |

Estimate reads, conditional writes, transactions and indexes from concrete access paths. Separate API, publisher and worker invocations and duration. Include EventBridge events, SQS operations and retries, S3 storage/requests, Cognito tier and MAU, CloudFront requests/transfer, log ingestion/storage, alarms, optional WAF/KMS/PITR and GitHub Actions minutes/storage.

Compute each service subtotal as measured or assumed billable units multiplied by the verified regional rate, applying published pricing tiers. Show optional-resource increments separately and disclose taxes, support, geographic transfer and free-tier treatment. Average cost per tenant is total platform cost divided by active tenants, with usage-weighted allocation for noisy tenants. Shared-resource tags alone cannot attribute pooled request usage.

Starter excludes the event path. Professional includes publication and queue processing. Enterprise uses the same core and adds only selected controls. Budget notifications are delayed and do not guarantee a spending ceiling.

## Pricing sources

- [Lambda](https://aws.amazon.com/lambda/pricing/)
- [API Gateway](https://aws.amazon.com/api-gateway/pricing/)
- [DynamoDB](https://aws.amazon.com/dynamodb/pricing/)
- [Cognito](https://aws.amazon.com/cognito/pricing/)
- [CloudFront](https://aws.amazon.com/cloudfront/pricing/)
- [S3](https://aws.amazon.com/s3/pricing/)
- [CloudWatch](https://aws.amazon.com/cloudwatch/pricing/)
- [EventBridge](https://aws.amazon.com/eventbridge/pricing/)
- [SQS](https://aws.amazon.com/sqs/pricing/)
- [WAF](https://aws.amazon.com/waf/pricing/)
- [KMS](https://aws.amazon.com/kms/pricing/)
- [Step Functions](https://aws.amazon.com/step-functions/pricing/)
- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
