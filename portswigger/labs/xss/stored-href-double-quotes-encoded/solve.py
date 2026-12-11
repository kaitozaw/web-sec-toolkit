#!/usr/bin/env python3
from lib.xss import driver


def main() -> None:
    ap = driver.arg_parser()
    ap.set_defaults(
        context="href",
        param="website",
        form_view="/post?postId=1",
        form_field=["name=clickme", "email=x@x.com", "comment=x"],
        click="text=clickme",
    )
    driver.report(driver.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
