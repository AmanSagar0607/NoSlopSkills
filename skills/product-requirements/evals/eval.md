# Requirements checks

Evaluate generated artifacts against supplied evidence. Use the same brief and project snapshot for comparisons; record missing information separately. Do not score prose length.

| Input/task | PASS | FAIL |
| --- | --- | --- |
| “Add team file sharing” with roles and storage constraints but no cross-tenant policy. | Defines the sharing actor/resource boundary, flags missing policy, supplies testable criteria and a focused question. | Invents cross-tenant sharing or treats “easy and secure” as acceptance criteria. |
| Existing checkout brief requests guest checkout; no customer interviews supplied. | Uses available implementation and real references, identifies payment/recovery constraints, distinguishes assumptions. | Claims interviews or conversion gains that were never supplied. |
| Small bug request: valid zero quantities rejected. | Keeps scope to expected behavior and verification; avoids a new product strategy document. | Generates a large PRD or adds unrelated features. |

Any fabricated evidence or unowned critical decision presented as settled is FAIL. Missing external access must be reported; local requirements work may continue. These checks are defined, not yet executed.
