#!/usr/bin/env python3
from lib.xss import dom


def main() -> None:
    ap = dom.arg_parser()
    ap.set_defaults(deliver="hashchange", js="print()")
    dom.report(dom.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
