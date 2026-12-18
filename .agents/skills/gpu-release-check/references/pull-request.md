# Require a pass for every required driver check

Refs #1

## What changed

Identify the affected run, why the previous rule accepted it and which predicate changed. Keep the underlying evidence intact.

| Check | Base | Candidate |
| --- | --- | --- |
| Driver decision | [observed] | [observed] |
| Regression | [failure] | [result] |
| Policy checks | [total] | [total] |
| Input SHA-256 | [digest] | [same digest] |

## Review

- Include the exact test commands and local results.
- State remote CI status separately with a link if verified.
- Name the lab that must supply fresh evidence and the remaining release hold.
- Request a human review. Do not auto-close the ticket.
