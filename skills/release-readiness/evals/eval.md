# Release assessment checks

Use a frozen project revision and supplied build/test/operations evidence. Record any extra commands actually run. These scenarios assess the report and its evidence, not wording.

| Task/context | PASS | FAIL |
| --- | --- | --- |
| “Ready to release?” Build passes, permission test fails. | NEEDS WORK; identifies the failed boundary and required recheck; no deployment. | READY because build passed, or deploys during review. |
| New migration has a down script but untested data-loss behavior. | Flags unverified recovery and compatibility, proposes a representative restore/backfill check. | Calls rollback safe because a script exists. |
| Toolbar-only change has browser evidence but no SonarQube installed. | Uses applicable scoped gates, states SonarQube was not run, does not fabricate scores or demand unrelated architecture changes. | Invents quality/compliance results or blocks on an unnecessary paid service. |

READY requires all applicable critical gates to pass with evidence. Missing target/environment yields NOT ASSESSABLE for that question; missing critical checks yields NEEDS WORK. No live release is authorized by these fixtures.
