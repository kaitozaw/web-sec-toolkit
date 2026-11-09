#!/usr/bin/env python3
from lib.sqli import union


def work(u: union.Union) -> bool:
    if u.dialect.version is None:
        return False
    version = u.value(u.dialect.version)
    if version is None:
        return False
    union.report(u)
    print("version:", version)
    return True


def main() -> None:
    args = union.arg_parser().parse_args()
    union.solve(args, work)


if __name__ == "__main__":
    main()
