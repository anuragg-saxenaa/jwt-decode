"""CLI entry point for jwt-decode."""

import argparse
import sys
import time
from datetime import timedelta

from .core import decode


RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"


def _colorize(s: str, color: str) -> str:
    return f"{color}{s}{RESET}"


def _fmt_ago(epoch: int) -> str:
    delta = abs(int(time.time()) - epoch)
    td = timedelta(seconds=delta)
    days = td.days
    secs = td.seconds
    if days > 0:
        return f"{days} day{'s' if days != 1 else ''} ago"
    if secs >= 3600:
        hours = secs // 3600
        return f"{hours} hour{'s' if hours != 1 else ''} ago"
    if secs >= 60:
        minutes = secs // 60
        return f"{minutes} min{'s' if minutes != 1 else ''} ago"
    return f"{secs} sec{'s' if secs != 1 else ''} ago"


def _human_output(result, use_color: bool = True) -> None:
    def c(s: str, color: str) -> str:
        return _colorize(s, color) if use_color else s

    print(f"{c('Header:', BOLD + CYAN)}")
    for k, v in result.header.items():
        print(f"  {c(k + ':', BOLD)} {v}")

    print(f"\n{c('Payload:', BOLD + CYAN)}")
    for k, v in result.payload.items():
        if k == "exp":
            if result.expired:
                print(f"  {c('exp:', BOLD)} {v}  {c(f'(EXPIRED {abs(result.expires_in)}s ago)', RED)}")
            else:
                print(f"  {c('exp:', BOLD)} {v}  {c(f'(expires in {result.expires_in}s)', GREEN)}")
        elif k == "iat":
            print(f"  {c('iat:', BOLD)} {v}  {c(f'(issued {_fmt_ago(v)})', YELLOW)}")
        else:
            print(f"  {c(k + ':', BOLD)} {v}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="jwt decode",
        description="Decode and inspect a JWT token (header + payload).",
    )
    parser.add_argument("token", help="The JWT token to decode")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--no-color", action="store_true", help="Disable ANSI color output")

    args = parser.parse_args(argv)

    token = args.token.strip()
    use_color = not args.no_color

    try:
        result = decode(token)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected decode error: {e}", file=sys.stderr)
        return 2

    if args.json:
        import json
        print(json.dumps(result.to_dict(), indent=2))
    else:
        _human_output(result, use_color)

    return 0


if __name__ == "__main__":
    sys.exit(main())
