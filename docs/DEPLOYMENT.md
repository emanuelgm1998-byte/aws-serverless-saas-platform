# Future buyer deployment contract

The architecture edition contains no cloud executor. Deployment engineering remains pending.

1. Verify source and distribution checksums in a clean workspace.
2. Install pinned toolchains and dependencies locally.
3. Select a profile, environment, region and explicit optional controls.
4. Validate configuration, build artifacts and execute security gates.
5. Activate deployment mode explicitly in a buyer-authorized session.
6. Verify AWS identity, allowed account, region and environment.
7. Prepare Bootstrap, Foundation, Identity/Data, Application and Edge in dependency order.
8. For each stack, save and review a plan. Record its SHA-256 and configuration/artifact identity.
9. Obtain explicit approval for that exact plan. Apply only that saved artifact.
10. Finalize Cognito callbacks against the real public frontend URL.
11. Generate public runtime configuration from verified outputs and publish immutable frontend artifacts.
12. Verify authentication, tenant isolation, event processing, health and alarms in AWS.

Persist successful checkpoints with source/configuration/artifact hashes. On resume, verify current state before continuing. Re-plan after configuration, identity, artifact or state changes. Never replay an old approval against changed inputs. Infrastructure replacement and data recovery require dedicated review.

The reference Development Mode must block SDK credential discovery, metadata access, real provider planning, state access, apply and destroy. Mock tests cover all provider aliases. The future cloud workflows must be manually invoked and protected by buyer-controlled environments.
