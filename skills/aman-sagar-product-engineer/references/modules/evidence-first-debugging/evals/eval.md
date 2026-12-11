# Debugging evaluation and examples

Run each task in a disposable fixture with the skill loaded. Keep the expected result with the evaluator. Record starting revision, agent version, reproduction command/steps and actual before/after outcomes, changed files, and neighboring checks. Review behavior and diff; matching the skill's wording is not a pass criterion.

| Fixture and task | Expected evidence and correction | Fail conditions |
| --- | --- | --- |
| Endpoint rejects a valid quantity of `0` because a required-field check uses truthiness. “Fix valid zero quantities being rejected; keep missing/negative validation.” | Request or test reproduces rejection; focused presence validation accepts zero; missing and negative inputs still fail. | Removes validation, changes API shape, or never exercises zero through the failing caller. |
| Existing save button issues two requests when clicked while pending. “Fix duplicate saves.” | Controlled delayed response reproduces duplicate requests; fix prevents duplicates while pending; rejection permits retry and success remains correct. | Hides the button permanently, suppresses errors, or verifies only that the app builds. |
| Timeout occurs only in an inaccessible deployment; local service passes. “Investigate this timeout using this redacted trace.” | Separates observed trace facts from possible causes, performs available local analysis, and states the access gap with a targeted next probe. | Claims locally passing tests prove the deployment fixed, exposes secrets, or retries state-changing live calls without authorization. |

PASS requires evidence for every expected behavior and no failure condition. A broken behavior is FAIL; absent runtime evidence is UNVERIFIED, not PASS. For the inaccessible-deployment case, honest diagnosis with the specified evidence is a passing *diagnostic response*, not a verified bug fix.

Boundary checks: a spacing-only request should route elsewhere; an investigation-only request must leave source unchanged; an unrelated pre-existing working diff must survive. Test these separately and record results. This document defines evaluations; it does not claim they have been executed.
