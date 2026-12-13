#!/usr/bin/env python3
from lib.csrf import driver


def main() -> None:
    ap = driver.arg_parser()
    ap.set_defaults(bypass="method-override")
    driver.report(driver.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
