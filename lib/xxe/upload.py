#!/usr/bin/env python3
import argparse

from .. import comment
from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/post?postId=1")
    ap.add_argument("--file", default="file:///etc/hostname")
    args = ap.parse_args()
    svg = vectors.SVG.format(uri=args.file).encode()
    comment.post(args.url, "see avatar", path=args.path, session=args.session, avatar=("a.svg", svg, "image/svg+xml"))


if __name__ == "__main__":
    main()
