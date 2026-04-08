import pytest
import time
from jwt_decode.core import decode, JWTResult


class TestDecode:
    def test_valid_token(self):
        # A valid HS256 JWT with no signature verification
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
        result = decode(token)
        assert isinstance(result, JWTResult)
        assert result.header == {"alg": "HS256", "typ": "JWT"}
        assert result.payload["sub"] == "1234567890"
        assert result.payload["name"] == "John Doe"
        assert result.valid is True

    def test_invalid_format_not_three_parts(self):
        with pytest.raises(ValueError, match="Invalid JWT format"):
            decode("not.a.jwt")

    def test_invalid_format_empty(self):
        with pytest.raises(ValueError):
            decode("")

    def test_expired_token(self):
        # This token has exp=1516242622 which is in the past relative to now
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwiaWF0IjoxNTE2MjM5MDIyfQ.XqQ7uSEwXGRnsO3WYx8e_VhBXLK_CFdy7qzL5W8K3kQ"
        result = decode(token)
        assert result.expired is True
        assert result.expires_in is not None
        assert result.expires_in < 0

    def test_payload_only_token(self):
        # Two-part JWT (JWS compact serialization without signature)
        token = "eyJhbGciOiJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0"
        result = decode(token)
        assert result.valid is True
        assert result.payload["sub"] == "1234567890"

    def test_result_to_dict(self):
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwiaWF0IjoxNTE2MjM5MDIyfQ.XqQ7uSEwXGRnsO3WYx8e_VhBXLK_CFdy7qzL5W8K3kQ"
        result = decode(token)
        d = result.to_dict()
        assert "header" in d
        assert "payload" in d
        assert "valid" in d
        assert "expired" in d
        assert "expires_in" in d
        assert "issued_at" in d


class TestDecodeEdgeCases:
    def test_whitespace_trimmed(self):
        token = "  eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwiaWF0IjoxNTE2MjM5MDIyfQ.XqQ7uSEwXGRnsO3WYx8e_VhBXLK_CFdy7qzL5W8K3kQ  "
        result = decode(token)
        assert result.valid is True

    def test_missing_iat_and_exp(self):
        # Token with no iat/exp claims
        token = "eyJhbGciOiJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.no_sig"
        result = decode(token)
        assert result.issued_at is None
        assert result.expires_in is None
        assert result.expired is False

    def test_malformed_header_base64(self):
        with pytest.raises(ValueError, match="Failed to decode JWT header"):
            decode("INVALID!data.eyJzdWIiOiIxMjM0NTY3ODkwIn0.no_sig")

    def test_malformed_payload_base64(self):
        with pytest.raises(ValueError, match="Failed to decode JWT payload"):
            decode("eyJhbGciOiJhbGciOiJIUzI1NiJ9.INVALID!data.no_sig")
