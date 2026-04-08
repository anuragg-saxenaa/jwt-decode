# Project Spec — jwt-decode

**Slug:** `jwt-decode`
**Created:** 2026-04-08
**Author:** ENG agent
**Status:** SPEC (→ BUILDING → SHIPPED)

---

## Problem
Developers and AI coding agents frequently need to quickly inspect a JWT token's contents (header, payload, claims) without launching a full library or website. Existing tools are either heavy or require online services. A local, dependency-free JWT inspector is needed.

## Solution
`jwt-decode` is a lightweight **Python CLI** that decodes a JWT (header + payload only — no signature verification), displays claims in readable format, checks expiry, and outputs JSON if requested.

## MVP Scope
- [ ] CLI: `jwt decode <token>` — decode and display header/payload
- [ ] Human-readable output with claim names and values
- [ ] Show `exp` → "expires in Xs" or "EXPIRED Xs ago"
- [ ] Show `iat` → "issued Xs ago"
- [ ] `--json` flag for structured JSON output
- [ ] `--no-color` flag for CI friendliness
- [ ] Exit codes: `0` success, `1` invalid JWT format, `2` decode error
- [ ] README with usage examples
- [ ] Tests (pytest)
- [ ] GitHub Actions CI (Python 3.10-3.12)

## Tech Stack
- Language: Python 3.10+
- No external dependencies (stdlib only: `base64`, `json`, `sys`)
- GitHub: `anuragg-saxenaa/jwt-decode` (public, MIT)

## Out of Scope (v1)
- Signature verification (would require `PyJWT`)
- Token generation / signing
- JWKS / JWKI support
- Entropy / strength analysis

---

## CLI Interface

```
jwt decode eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c

Header:
  alg: HS256
  typ: JWT

Payload:
  sub: 1234567890
  name: John Doe
  iat: 1516239022  (issued 4387 days ago)
  exp: 1516242622  (expires in -4387 days — EXPIRED)
```

`--json` output:
```json
{
  "header": {"alg": "HS256", "typ": "JWT"},
  "payload": {"sub": "1234567890", "name": "John Doe", "iat": 1516239022, "exp": 1516242622},
  "valid": true,
  "expired": true,
  "expires_in": -378828072,
  "issued_at": 1516239022
}
```
