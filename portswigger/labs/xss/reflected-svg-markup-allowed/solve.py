#!/usr/bin/env python3
from lib.xss import bruteforce


def main() -> None:
    bruteforce.report(bruteforce.solve(bruteforce.arg_parser().parse_args()))


if __name__ == "__main__":
    main()
