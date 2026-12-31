from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

import httpx

from ..client import base_parser
from .vectors import MARKER

WORKERS = 10
TIMEOUT = 15.0
RETRIES = 2

_DATA = Path(__file__).parent / "data"
TAGS = json.loads((_DATA / "tags.json").read_text())
EVENTS = json.loads((_DATA / "events.json").read_text())


def _base_url(url: str) -> str:
    p = urlparse(url if "//" in url else f"//{url}")
    return f"{p.scheme or 'https'}://{p.netloc}"


def _allowed(base, cookies, path, param, markup) -> bool:
    probe = f"{MARKER}{markup}"
    for attempt in range(RETRIES + 1):
        try:
            with httpx.Client(http2=False, timeout=TIMEOUT, follow_redirects=False) as c:
                resp = c.get(f"{base}{path}", params={param: probe}, cookies=cookies)
            return resp.status_code == 200 and probe in (resp.text or "")
        except httpx.TransportError:
            if attempt == RETRIES:
                return False
    return False


def _filter(base, cookies, path, param, candidates, markup):
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        hits = ex.map(lambda c: _allowed(base, cookies, path, param, markup(c)), candidates)
    return [c for c, ok in zip(candidates, hits) if ok]


def allowed_tags(base, cookies, path, param, tags=TAGS):
    return _filter(base, cookies, path, param, tags, lambda t: f"<{t}>")


def allowed_events(base, cookies, path, param, tag, events=EVENTS):
    return _filter(base, cookies, path, param, events, lambda e: f"<{tag} {e}=1>")


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/")
    ap.add_argument("--param", default="search")
    ap.add_argument("--event-tag", help="tag used to probe event handlers (default: first allowed tag)")
    args = ap.parse_args()

    base = _base_url(args.url)
    cookies = {"session": args.session} if args.session else None
    tags = allowed_tags(base, cookies, args.path, args.param)
    if not tags:
        sys.exit("no tags allowed; check --path / --param (reflection point)")
    tag = args.event_tag or tags[0]
    events = allowed_events(base, cookies, args.path, args.param, tag)
    print("allowed tags:  ", ", ".join(tags))
    print(f"allowed events (on <{tag}>):", ", ".join(events) if events else "(none)")


if __name__ == "__main__":
    main()
