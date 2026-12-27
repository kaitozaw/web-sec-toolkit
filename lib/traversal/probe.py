#!/usr/bin/env python3
import argparse

from ..client import base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default=vectors.PATH)
    ap.add_argument("--param", default=vectors.PARAM)
    ap.add_argument("--file", default=vectors.FILE)
    ap.add_argument("--start", default=vectors.START)
    args = ap.parse_args()
    for template in vectors.TECHNIQUES:
        value = vectors.build(template, args.file, args.start)
        resp = vectors.send(args.url, args.path, args.param, value, session=args.session)
        ctype = resp.headers.get("content-type", "")
        print(f"===== {value!r}  [{resp.status_code}, {len(resp.content)}B, {ctype}]")
        print(vectors.text_or_note(resp))


if __name__ == "__main__":
    main()
