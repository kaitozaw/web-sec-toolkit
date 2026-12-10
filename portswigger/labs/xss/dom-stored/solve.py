#!/usr/bin/env python3
from lib.xss import driver


def main() -> None:
    ap = driver.arg_parser()
    ap.set_defaults(
        param="comment",
        context="stored",
        form_view="/post?postId=1",
        form_field=["name=x", "email=x@x.com", "website=https://x.net"]
    )
    driver.report(driver.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
