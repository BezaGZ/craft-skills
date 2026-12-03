---
name: security
description: Security requirements and checklist based on OWASP ASVS 5.0 and OWASP Top 10:2025, with a guide to rebuilding users and passwords in existing systems. Use when specifying or reviewing changes that touch authentication, permissions, personal data, money, secrets, uploaded files or external services.
---

# Security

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
- [ ] No stack traces, versions or debug files exposed — 13.4.2 (L2).

**Supply chain** (A03)
- [ ] Dependency policy applied — 15.1.1, 15.2.1 (L1).

**Design and integrity** (A06, A08)
- [ ] Business abuse risks (amounts, discounts, repetitions) in the spec.
- [ ] Updates and third-party data verified before use.

**Logging and errors** (A09, A10)
- [ ] Logins, permission changes and sensitive operations are logged — 16.3.1 (L2);
      logs go to a separate system — 16.4.3 (L2).
- [ ] No personal data, tokens or passwords in logs — 16.2.5 (L2).
- [ ] An error does not leave operations half done or reveal internal details — 16.5.1,
      16.5.3 (L2).

## Rebuilding users in an existing system
See `users-and-passwords.md`.
