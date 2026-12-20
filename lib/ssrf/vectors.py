from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import quote

import httpx

from ..client import Target

BODY = "stockApi=1"
_DATA = Path(__file__).parent / "data"


def load(name: str) -> list[str]:
    return json.loads((_DATA / f"{name}.json").read_text())


def set_field(form: str, field: str, value: str) -> str:
    enc = quote(value, safe="%")
    return re.sub(rf"({re.escape(field)}=)[^&]*", lambda m: m.group(1) + enc, form, count=1)


def send(url: str, path: str, param: str, value: str, *, body: str = BODY, session: str | None = None) -> httpx.Response:
    form = set_field(body, param, value)
    with Target.from_url(url, session=session, http2=False) as t:
        return t.post(path, content=form, headers={"Content-Type": "application/x-www-form-urlencoded"})


_RANGE = re.compile(r"^(\d+\.\d+\.\d+\.)(\d+)-(\d+)(:\d+)?$")


def expand_hosts(entries: list[str]) -> list[str]:
    out: list[str] = []
    for e in entries:
        m = _RANGE.match(e)
        if m:
            base, lo, hi, port = m.groups()
            out += [f"{base}{i}{port or ''}" for i in range(int(lo), int(hi) + 1)]
        else:
            out.append(e)
    return out


def rescheme(value: str, scheme: str) -> str:
    if scheme == "keep":
        return value
    for pre in ("https://", "http://"):
        if value.startswith(pre):
            return f"{scheme}://{value[len(pre):]}"
    for pre in ("https:", "http:"):
        if value.startswith(pre):
            return f"{scheme}:{value[len(pre):]}"
    return value
