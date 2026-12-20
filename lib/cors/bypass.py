#!/usr/bin/env python3
import argparse
from concurrent.futures import ThreadPoolExecutor

from ..client import base_parser
from . import vectors

WORKERS = 15


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/accountDetails")
    ap.add_argument("--trusted", default="trusted.com", help="whitelisted origin host (replaces trusted.com)")
    ap.add_argument("--attacker", default="attacker.com", help="attacker host (replaces attacker.com)")
    ap.add_argument("--list", default="origins")
    args = ap.parse_args()

    cands = [
        o.replace("trusted.com", args.trusted).replace("attacker.com", args.attacker)
        for o in vectors.load(args.list)
    ]

    def fire(o: str):
        try:
            r = vectors.send(args.url, args.path, o, session=args.session)
            acao = r.headers.get("access-control-allow-origin", "")
            acac = r.headers.get("access-control-allow-credentials", "")
            hit = "HIT" if acao == o and acac == "true" else ""
            return o, r.status_code, acao, acac, hit
        except Exception as e:  # noqa: BLE001
            return o, "ERR", str(e)[:40], "", ""

    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        rows = list(ex.map(fire, cands))
    for o, st, acao, acac, hit in rows:
        print(f"{hit:<3} {st:>4}  {o[:52]:<52}  ACAO={acao} ACAC={acac}")


if __name__ == "__main__":
    main()
