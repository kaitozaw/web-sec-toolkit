#!/usr/bin/env python3
from lib.xss import driver


def main() -> None:
    ap = driver.arg_parser()
    ap.set_defaults(
        context="csp",
        base=["token=;script-src-elem 'unsafe-inline'"],
    )
    driver.report(driver.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
