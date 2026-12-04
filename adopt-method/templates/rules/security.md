---
paths:
  - "[auth, permissions and config globs]"
---
# Security rules

Sources: OWASP ASVS 5.0, level [L1 | L2 | L3]; `security` skill.

- Authentication: [provider | own]; session [cookie | token], life [X], inactivity [Y].
- Permissions: matrix in `docs/design/permissions.md`; every route has a scope test.
- Audit log: [operations and fields].
- Secrets only in the environment; `.env.example` lists them without values. The app
  refuses to start with missing or invalid configuration (12-Factor III).
- Headers, CORS (no `*`), rate limit and body size: [values].
- No personal data or secrets in logs (ASVS 16.2.5).
- Verify: [dependency audit and secret scan commands].
