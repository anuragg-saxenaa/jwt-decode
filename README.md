# jwt-decode

**Lightweight JWT inspector CLI — no dependencies, stdlib only.**

Decode and inspect a JWT token's header and payload in your terminal.

```
pip install jwt-decode
jwt decode <token>
```

Or install from source:

```
pip install -e .
jwt decode <token>
```

Or run without installing:

```
python -m jwt_decode <token>
```

## Features

- Decode JWT header + payload (no signature verification — keeps it dependency-free)
- Human-readable output with claim names
- `exp` → shows "expires in Xs" or "EXPIRED Xs ago"
- `iat` → shows "issued Xs ago"
- `--json` for structured JSON output
- `--no-color` for CI/automation friendliness
- Exit codes: `0` success, `1` invalid format, `2` decode error
- Python 3.10+, zero external dependencies

## Usage

### Human output (default)

```
$ jwt decode eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c

Header:
  alg: HS256
  typ: JWT

Payload:
  sub: 1234567890
  name: John Doe
  iat: 1516239022  (issued 4387 days ago)
  exp: 1516242622  (expires in -4387 days — EXPIRED)
```

### JSON output

```
$ jwt decode --json eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c
{
  "header": {"alg": "HS256", "typ": "JWT"},
  "payload": {"sub": "1234567890", "name": "John Doe", "iat": 1516239022, "exp": 1516242622},
  "valid": true,
  "expired": true,
  "expires_in": -378828072,
  "issued_at": 1516239022
}
```

### CI / no color

```
jwt decode --no-color <token>
```

## Install

```bash
pip install -e .
```

## Test

```bash
pytest
```

## License

MIT
