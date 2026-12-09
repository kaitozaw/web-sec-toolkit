#!/usr/bin/env python3
from lib.xss import dom


def main() -> None:
    ap = dom.arg_parser()
    ap.set_defaults(
        param="comment",
        context="stored",
        form_view="/post?postId=1",
        form_field=["name=x", "email=x@x.com", "website=https://x.net"],
    )
    dom.report(dom.solve(ap.parse_args()))


if __name__ == "__main__":
    main()
