#!/usr/bin/env python3
from lib.dom import driver


def main() -> None:
    ap = driver.arg_parser()
    ap.set_defaults(vector="cookie", path="/product?productId=1")
    driver.report(driver.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
