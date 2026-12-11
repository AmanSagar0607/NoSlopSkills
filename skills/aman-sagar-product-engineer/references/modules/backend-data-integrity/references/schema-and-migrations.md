# Schema and migrations

- Model entities, keys, relationships, cardinality, ownership, and tenant scope from actual requirements. Select types, nullability, uniqueness, foreign keys, and checks to enforce stated invariants.
- Check normalization deliberately: store atomic values (1NF), avoid dependence on only part of a composite key (2NF), separate transitive non-key dependencies (3NF), and examine determinants that are not candidate keys when BCNF violations matter. Denormalize only for a demonstrated access/performance need with a consistency owner and update strategy.
- Derive indexes from real filter/join/order patterns. Inspect query plans with representative data; do not claim improvements from adding an index by intuition. Include write cost and tenant-leading access where appropriate.
- Check old data before adding constraints; plan duplicates/null remediation without silently deleting records. Consider lock duration, table size, online index capabilities, and mixed-version application compatibility for the installed engine.
- Prefer a staged expand/backfill/validate/contract plan when a direct change would interrupt use. State which steps are reversible, what data would be lost by reversal, backup/restore requirements, and the next compatible application version. A down migration is not proof of safe recovery.
- Scope retention and deletion to the authorized records, including dependent rows, exports, and backups where policy requires. Use synthetic fixtures in tests. Do not run production migrations or recovery drills without authorization.

Official version-sensitive examples: PostgreSQL [constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) and [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html). Check the installed engine/version rather than assuming the current documentation applies. For another database, use its official equivalents.
