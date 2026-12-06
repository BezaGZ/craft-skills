---
name: security
description: "Security checklist from OWASP ASVS 5.0 and Top 10:2025, plus migrating users and passwords. Use for changes touching auth, permissions, personal data, money or secrets."
---

# Security

This skill is a checklist. Building the change itself follows the `cycle` skill, at full
level when it touches authentication, permissions, personal data, money or secrets.

## Sources
- OWASP (2025). *Application Security Verification Standard 5.0.0*. github.com/OWASP/ASVS
- OWASP. *Top 10:2025*. owasp.org/Top10/2025
- OWASP. *Cheat Sheet Series* (Password Storage, Session Management, Authentication,
  Secrets Management, File Upload).
- Official security documentation of the project's framework (look it up with
  `adopt-method/stack.md`).

**How to cite ASVS:** `v5.0.0-<chapter>.<section>.<requirement>` (e.g. `v5.0.0-6.2.1`);
the official CSV lists it as `V6.2.1`. If a requirement cannot be cited with its ID or a
source, it is marked "not verified".

## Level (ASVS 5.0, "What is the ASVS")
- **L1:** minimum starting point (~20% of the requirements).
- **L2:** the target for most applications.
- **L3:** highest assurance; OWASP gives the example that a bank can hardly justify less.
The level is decided by risk with the owner in the `adopt-method` interview. When in
doubt, L2. Each checklist item states its level.

## Before exposing an endpoint (house rule)
Three questions, answered in the plan before the route is built:
1. **Who may call it?** Role or permission, denied by default (ASVS 8.2.1, enforced on
   the server: 8.3.1).
2. **Which rows does it see?** Scope applied in the query itself, not filtered after
   (OWASP API Security Top 10:2023, API1).
3. **What goes to the audit log?** Operation, who, when, what changed (ASVS 16.2.1,
   16.3.3).
An answer that nobody has approved is a "Pending decision", and the route waits.

## Errors returned to the client
- One format for every error, such as Problem Details (RFC 9457).
- Business error codes are a closed list, defined in one place and translated in one
  place; the client never has to parse a message.
- No stack trace, SQL or file path in the response (ASVS 16.5.1); a correlation id links
  the response to the server log.

## Checklist
Browser items (cookies, headers, CORS, HTML) apply only if there is a web client.

**Access control** (A01)
- [ ] Permission checked on the server, not only in the UI — 8.2.1, 8.3.1 (L1).
- [ ] IDs in the URL or body do not allow reading other people's resources — 8.2.2 (L1).
- [ ] One customer's or company's data not reachable from another, if applicable —
      8.2.2 (L1).
- [ ] Failed authorization attempts are logged — 16.3.2 (L2).

**Authentication and sessions** (A07)
- [ ] Passwords at least 8 characters, 15 recommended — 6.2.1 (L1); checked against
      breached passwords — 6.2.12 (L2).
- [ ] Storage per OWASP Password Storage (see `users-and-passwords.md`) — 11.4.2 (L2).
- [ ] Attempt limits against brute force — 6.3.1 (L1).
- [ ] MFA available — 6.3.3 (L2).
- [ ] Password recovery does not bypass MFA — 6.4.3 (L2).
- [ ] Logging out invalidates the session on the server — 7.4.1 (L1); when a factor
      changes, offer to end the other sessions — 7.4.3 (L2).
- [ ] Cookies with `Secure` — 3.3.1 (L1); `SameSite` and `HttpOnly` — 3.3.2, 3.3.4 (L2).

**Validation and injection** (A05)
- [ ] All input validated on the server — 2.2.1, 2.2.2 (L1).
- [ ] Parameterized queries; no SQL or commands built from text — 1.2.4 (L1).
- [ ] Output encoded for its context (HTML, URL) — 1.2.1, 1.3.1 (L1).

**Uploaded files** (ASVS ch. 5, if applicable)
- [ ] Type, size and name validated; stored outside the public root.

**Cryptography** (A04)
- [ ] TLS on all communication — 12.1.1, 12.2.1 (L1).
- [ ] No cryptographic keys in the code.

**Secrets** (A07, credentials in code)
- [ ] Secrets outside the repository; a secrets manager — 13.3.1 (L2).
- [ ] Any secret that was ever in the history is rotated; deleting it is not enough.

**Configuration** (A02)
- [ ] Security headers — 3.4.1, 3.4.2 (L1), 3.4.3 (L2); restricted CORS.
- [ ] Debug modes off in production — 13.4.2 (L2); no version information exposed —
      13.4.6 (L3).

**Supply chain** (A03)
- [ ] Dependency policy applied — 15.1.1, 15.2.1 (L1).

**Design and integrity** (A06, A08)
- [ ] Business abuse risks (amounts, discounts, repetitions) in the spec.
- [ ] Updates and third-party data verified before use.

**Logging and errors** (A09, A10)
- [ ] Authentication events are logged — 16.3.1 (L2); other sensitive operations —
      16.3.3 (L2);
      logs go to a separate system — 16.4.3 (L2).
- [ ] No personal data, tokens or passwords in logs — 16.2.5 (L2).
- [ ] An error does not leave operations half done or reveal internal details — 16.5.1,
      16.5.3 (L2).

## Rebuilding users in an existing system
See `users-and-passwords.md`.
