# Upgrade procedure

Keep architecture revisions separate from deployable product releases. Review schema and stack-contract changes before migrating an implementation. Configuration migrations must be deterministic and preserve explicit security selections. Snapshot existing configuration and verify its hash. Review changes to persistent resource ownership and data keys. Require fresh plan approval after migration.

The architecture edition has no deployed state or data migration to execute.
