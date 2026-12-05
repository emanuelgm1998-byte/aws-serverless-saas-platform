# Configuration contract

The draft schema describes security invariants and reference profile defaults. The JSON profiles are directly parseable YAML-compatible objects. platform.example.yaml gives a readable equivalent. These are architecture inputs, with complete product configuration and Terraform generation pending.

The schema rejects unknown fields, disabled tenant isolation, disabled authorization and unsupported tenancy/API choices. Development Mode rejects deployment_enabled=true. Starter disables the asynchronous path. Optional WAF and PITR default to false in every profile. Mode changes alone do not authorize cloud execution.

The sample API timeout ceiling is 30 seconds for synchronous request processing. Worker sizing will have a separate contract. MFA values describe Cognito pool settings. Client enrollment and account recovery flows require implementation testing. WAF refers to optional CloudFront protection, with direct-origin limitations documented in ARCHITECTURE-DECISIONS.md.

Installation validation must check actual region support, callback URLs, certificates, state ownership, concurrency budgets and event/worker dependencies. JSON Schema alone cannot verify these external conditions. Schema changes and generation behavior require versioned migration tests.
