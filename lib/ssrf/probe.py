#!/usr/bin/env python3
import argparse

from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/product/stock")
    ap.add_argument("--param", default="stockApi")
    ap.add_argument("--target", default="http://localhost/admin")
    ap.add_argument("--body", default=vectors.BODY)
    args = ap.parse_args()
    resp = vectors.send(args.url, args.path, args.param, args.target, body=args.body, session=args.session)
    print(resp.text)


if __name__ == "__main__":
    main()
