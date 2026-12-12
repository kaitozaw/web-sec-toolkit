from __future__ import annotations

import argparse
import sys
from collections.abc import Iterator
from dataclasses import dataclass
from urllib.parse import urlparse

from ..browser import launch
from ..client import base_parser
from . import contexts, source


@dataclass
class Hit:
    source: str
    context: str
    payload: str
    url: str


def arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/")
    ap.add_argument("--param", default="search")
    ap.add_argument("--base", action="append", metavar="KEY=VALUE", default=[])
    ap.add_argument("--source", choices=["query", "fragment", "query-focus", "hashchange"])
    ap.add_argument("--context", choices=[c.name for c in contexts.CANDIDATES])
    ap.add_argument("--payload", metavar="MARKUP", help="exact breakout markup to fire; {js} is replaced by --js")
    ap.add_argument("--js", default=contexts.ALERT)
    ap.add_argument("--form-view", metavar="PATH")
    ap.add_argument("--form-field", action="append", metavar="KEY=VALUE", default=[])
    ap.add_argument("--submit", default="button[type=submit]")
    ap.add_argument("--click", metavar="SELECTOR")
    ap.add_argument("--headful", action="store_true")
    return ap


def _base(pairs: list[str]) -> dict[str, str]:
    return dict(p.split("=", 1) for p in pairs)


def _sources(name: str | None) -> list[source.Source]:
    if name is None:
        return source.CANDIDATES
    return [src for src in source.ALL if src.name == name]


def _contexts(name: str | None, probe: str) -> list[contexts.Context]:
    if name:
        return [c for c in contexts.CANDIDATES if c.name == name]
    return contexts.ranked(probe)


def _vectors(args: argparse.Namespace, probe: str) -> Iterator[tuple[str, str]]:
    if args.payload is not None:
        yield "custom", args.payload.replace("{js}", args.js)
        return
    for ctx in _contexts(args.context, probe):
        for payload in ctx.payloads(args.js):
            yield ctx.name, payload


def _form(browser, args: argparse.Namespace, after=None) -> Hit | None:
    extra = {f"[name={k}]": v for k, v in _base(args.form_field).items()}
    for label, payload in _vectors(args, ""):
        fields = {f"[name={args.param}]": payload, **extra}
        if browser.form_fired(args.form_view, fields, args.submit, after=after):
            return Hit("form", label, payload, args.form_view)
    return None


def solve(args: argparse.Namespace) -> Hit | None:
    host = urlparse(args.url if "//" in args.url else f"//{args.url}").netloc
    base = _base(args.base)
    def _click(page):
        try:
            page.click(args.click, timeout=2000)
        except Exception:
            pass

    after = _click if args.click else None
    with launch(host, session=args.session, headless=not args.headful) as browser:
        if args.form_view:
            return _form(browser, args, after)
        for src in _sources(args.source):
            prime = src.prime(args.path, base)
            probe = browser.dom(src.url(args.path, args.param, contexts.MARKER, base))
            if not src.blind and contexts.MARKER not in probe:
                continue
            for label, payload in _vectors(args, probe):
                url = src.url(args.path, args.param, payload, base)
                if browser.fired(url, after=after, prime=prime):
                    return Hit(src.name, label, payload, url)
    return None


def report(hit: Hit | None) -> None:
    if hit is None:
        sys.exit("no payload fired; check --path / --param / --source")
    print("source:  ", hit.source)
    print("context: ", hit.context)
    print("payload: ", hit.payload)
    print("url:     ", hit.url)


def main() -> None:
    report(solve(arg_parser().parse_args()))


if __name__ == "__main__":
    main()
