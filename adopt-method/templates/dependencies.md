# Dependencies — policy

## Sources
- OpenSSF, *Secure Supply Chain Consumption Framework* (S2C2F). github.com/ossf/s2c2f
- Google, *Third-party policy*. opensource.google/docs/thirdparty
- OWASP Top 10:2025, A03 *Software Supply Chain Failures*.
- OpenSSF Scorecard (scorecard.dev); OSV (osv.dev).

S2C2F level as agreed in the interview: level 1 at minimum; level 2 if there is
sensitive data or more than one person. This policy is optional.

## Before adding a dependency
- Does the language, framework or platform already solve it? If so, do not add it.
- Scorecard as a signal, not a numeric minimum (check maintenance and dangerous workflows).
- No known vulnerabilities (OSV); recent maintenance; compatible license.
- Whoever approves it is responsible for maintaining it.

## Fixed configuration
- Pinned versions with a lockfile or the stack's equivalent; a single version of each
  library in the project when the package manager allows it.
- Reproducible install in CI (the package manager's "clean install" command).
- Package install scripts blocked unless approved, if the package manager allows it.
- Automated updates grouped and with a waiting period (cooldown) for new versions.
- Vulnerability scanning on every change (PR or CI, if they exist; otherwise before each
  delivery).
- CI actions pinned by commit (if GitHub Actions is used).

## Updates
| Type | When | How |
|---|---|---|
| Security patch | As soon as possible | Read the changelog and the lockfile diff before merging: green CI does not detect malicious code |
| Minor | Periodically | Grouped, green CI |
| Major | Planned | Full cycle with an ADR |

## If a compromised dependency is found
Stop deployments → identify versions and usages → pin a safe version or remove it →
rotate exposed credentials → deploy and record the incident.
