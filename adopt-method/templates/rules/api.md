---
paths:
  - "[API source glob]"
---
# API rules

Sources: [framework documentation, major version]; RFC 9457; OWASP API Security Top 10
(2023).

## Before exposing an endpoint (house rule)
1. Who may call it? (role, denied by default)
2. Which rows does it see? (scope applied in the query, not after)
3. What goes to the audit log?
If any answer is "Pending decision", the endpoint is not built.

## Contract and errors
- Contract: [generated OpenAPI | written]; the frontend learns about changes by [how].
- Errors: one format (RFC 9457 problem details). Business codes are a closed set,
  translated in one place; no stack traces or SQL in responses; correlation id.
- Input: separate input model, unknown fields rejected, maximum lengths (API3:2023).

## Lists
- Pagination, filters, search and sort on the server; page cap [N] (API4:2023).
  Exception: closed catalogs under [N] rows.
- Budget: [list query under X ms with N rows], measured with [script].

- Verify: [commands].
