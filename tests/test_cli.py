import pytest
import sys
import io
from jwt_decode.cli import main


class TestCLI:
    def test_decode_valid_token(self, capsys):
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
        exit_code = main(["decode", token])
        assert exit_code == 0
        out = capsys.readouterr().out
        assert "Header" in out
        assert "HS256" in out
        assert "Payload" in out
        assert "1234567890" in out

    def test_decode_invalid_token(self, capsys):
        exit_code = main(["decode", "not.a.valid.jwt"])
        assert exit_code == 1
        err = capsys.readouterr().err
        assert "Error" in err

    def test_decode_json_flag(self, capsys):
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwiaWF0IjoxNTE2MjM5MDIyfQ.XqQ7uSEwXGRnsO3WYx8e_VhBXLK_CFdy7qzL5W8K3kQ"
        exit_code = main(["decode", "--json", token])
        assert exit_code == 0
        out = capsys.readouterr().out
        import json
        data = json.loads(out)
        assert data["header"]["alg"] == "HS256"
        assert data["valid"] is True

    def test_decode_no_color_flag(self, capsys):
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwiaWF0IjoxNTE2MjM5MDIyfQ.XqQ7uSEwXGRnsO3WYx8e_VhBXLK_CFdy7qzL5W8K3kQ"
        exit_code = main(["decode", "--no-color", token])
        assert exit_code == 0
        out = capsys.readouterr().out
        # Should not contain ANSI escape codes
        assert "\033[" not in out
