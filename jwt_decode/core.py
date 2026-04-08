"""Core JWT decoding logic — stdlib only."""

import base64
import json
import time
from dataclasses import dataclass


@dataclass
class JWTResult:
    header: dict
    payload: dict
    valid: bool
    expired: bool
    expires_in: int | None  # seconds; negative = expired
    issued_at: int | None

    def to_dict(self) -> dict:
        return {
            "header": self.header,
            "payload": self.payload,
            "valid": self.valid,
            "expired": self.expired,
            "expires_in": self.expires_in,
            "issued_at": self.issued_at,
        }


def _base64url_decode(data: str) -> bytes:
    """Decode base64url-encoded string, adding padding if needed."""
    # Add padding
    rem = len(data) % 4
    if rem:
        data += "=" * (4 - rem)
    return base64.urlsafe_b64decode(data)


def decode(token: str) -> JWTResult:
    """
    Decode a JWT (header + payload only; no signature verification).
    Raises ValueError if the token format is invalid.
    """
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("Invalid JWT format: expected 3 parts separated by '.'")

    try:
        header_bytes = _base64url_decode(parts[0])
        header = json.loads(header_bytes.decode("utf-8"))
    except Exception as e:
        raise ValueError(f"Failed to decode JWT header: {e}") from e

    try:
        payload_bytes = _base64url_decode(parts[1])
        payload = json.loads(payload_bytes.decode("utf-8"))
    except Exception as e:
        raise ValueError(f"Failed to decode JWT payload: {e}") from e

    now = int(time.time())
    exp = payload.get("exp")
    iat = payload.get("iat")

    expired = False
    expires_in: int | None = None
    if exp is not None:
        expires_in = exp - now
        expired = expires_in < 0

    return JWTResult(
        header=header,
        payload=payload,
        valid=True,  # format valid; signature NOT verified
        expired=expired,
        expires_in=expires_in,
        issued_at=iat,
    )
