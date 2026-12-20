#!/usr/bin/env python3
import argparse

from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/accountDetails")
    ap.add_argument("--origin", default="https://example.com")
    args = ap.parse_args()
    resp = vectors.send(args.url, args.path, args.origin, session=args.session)
    print(f"HTTP {resp.status_code}")
    for k, v in resp.headers.items():
        print(f"{k}: {v}")
    print()
    print(resp.text)


if __name__ == "__main__":
    main()
