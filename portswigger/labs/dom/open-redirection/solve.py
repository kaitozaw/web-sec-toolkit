#!/usr/bin/env python3
from lib.dom import redirect


def main() -> None:
    redirect.report(redirect.solve(redirect.arg_parser().parse_args()))


if __name__ == "__main__":
    main()
