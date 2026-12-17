#!/usr/bin/env python3
from lib.cors import driver


def main() -> None:
    ap = driver.arg_parser()
    ap.set_defaults(vector="reflect", sink="/log")
    driver.report(driver.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
