#!/usr/bin/env python3
from lib.xss import dom


def main() -> None:
    dom.report(dom.solve(dom.arg_parser().parse_args()))


if __name__ == "__main__":
    main()
