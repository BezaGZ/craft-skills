# Rebuilding users and passwords in an existing system

Sources: OWASP, *Password Storage Cheat Sheet* (sections "Password Hashing Algorithms",
"Upgrading Legacy Hashes", "Pre-hashing"); OWASP ASVS 5.0 ch. 6 and 7; Fowler,
*StranglerFigApplication* (martinfowler.com). Check current parameters when applying it.

## Questions first
- How are passwords stored today? (plain text, fast hash, bcrypt…)
- Cookie sessions or tokens? How long do they last?
- Current role and permission model? In code, in the database, or mixed?
- Duplicate, email-less or shared accounts? Inactive users?
- Can a password change be forced? Is MFA wanted?

## Target algorithm (OWASP order)
1. **Argon2id** — at least 19 MiB of memory, 2 iterations, parallelism 1.
2. **scrypt**, if Argon2id is not available.
3. **bcrypt** only in legacy systems — work factor ≥ 10, 72-byte limit.
4. **PBKDF2** if FIPS-140 is required.
Store the algorithm and parameters with each hash (PHC format) so they can be upgraded
later.

## Migrating without forcing everyone to change
1. **Wrap the old hash** with the new algorithm (`argon2id(old_hash)`). It reduces
   exposure during the migration; it is **not equivalent** to a direct hash. Consider a
   pepper stored outside the database. If wrapping with bcrypt, encode the old hash (hex
   or base64) to avoid null bytes.
2. **On login**, verify with the wrapped scheme and replace it with a direct hash of the
   password.
3. **Inactive users:** expire their password after a period and require a reset.
4. If they are in plain text today: hash all of them immediately; it is urgent.

## Sessions and recovery
- When the session or permission scheme changes, invalidate existing sessions.
- Rotate token signing secrets if they were exposed.
- Password recovery does not bypass MFA (ASVS `v5.0.0-6.4.3`); when a factor changes,
  offer to end the other sessions (`v5.0.0-7.4.3`).

## Roles and permissions
- Mapping table: old role or permission → new one, approved by the owner.
- Migrate piece by piece with Strangler Fig: the new user module first handles login and
  then absorbs permissions, while the old one keeps working.
- Characterize first (`testing` skill): one test per role checking what it can and cannot
  do, before and after.
- Schema changes follow the `data-migration` skill.
