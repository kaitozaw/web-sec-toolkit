#!/usr/bin/env python3
from lib.xss import driver


def main() -> None:
    driver.report(driver.solve(driver.arg_parser().parse_args()))


if __name__ == "__main__":
    main()
