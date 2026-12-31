from __future__ import annotations

import argparse
import sys
from collections.abc import Iterator
from dataclasses import dataclass

import httpx

from ..browser import launch
from ..client import base_parser, kv, origin
from . import vectors
from .vectors import MARKER


@dataclass
class Hit:
    source: str
    context: str
    payload: str
    url: str


def _sources(name: str | None) -> list[vectors.Source]:
    if name is None:
        return vectors.AUTO_SOURCES
    return [vectors.SOURCE[name]]


def _contexts(name: str | None, probe: str) -> list[str]:
    if name is None:
        return vectors.ranked(probe)
    return [name]


def _vectors(args: argparse.Namespace, probe: str) -> Iterator[tuple[str, str]]:
    if args.payload is not None:
        yield "custom", args.payload.replace("{js}", args.js)
        return
    for ctx in _contexts(args.context, probe):
        for payload in vectors.payloads(ctx, args.js):
            yield ctx, payload


def _form(browser, args: argparse.Namespace, after) -> Hit | None:
    extra = {f"[name={k}]": v for k, v in kv(args.form_field).items()}
    for label, payload in _vectors(args, ""):
        fields = {f"[name={args.param}]": payload, **extra}
        if args.expect_attr:
            ok = browser.form_attr_fired(args.form_view, fields, args.submit,
                                         args.expect_attr, args.expect_attr_name, args.js, after=after)
        else:
            ok = browser.form_fired(args.form_view, fields, args.submit, after=after)
        if ok:
            return Hit("form", label, payload, args.form_view)
    return None


def _search(browser, args: argparse.Namespace, base: dict, after, probes: list) -> Hit | None:
    for src in _sources(args.source):
        prime = src.prime(args.path, base)
        probe = browser.dom(src.url(args.path, args.param, MARKER, base))
        probes.append((src.name, probe))
        if not src.blind and MARKER not in probe:
            continue
        for label, payload in _vectors(args, probe):
            url = src.url(args.path, args.param, payload, base)
            if args.expect_attr:
                ok = browser.attr_fired(url, args.expect_attr, args.expect_attr_name, args.js,
                                        after=after, prime=prime)
            else:
                ok = browser.fired(url, after=after, prime=prime)
            if ok:
                return Hit(src.name, label, payload, url)
    return None


def _reflection(lab, args, base, probes) -> list[tuple[str, list[str], list[str]]]:
    cookies = {"session": args.session} if args.session else None
    out = []
    for name, dom in probes:
        src = vectors.SOURCE[name]
        raw = ""
        if not src.blind:
            url = lab + src.url(args.path, args.param, MARKER, base).split("#", 1)[0]
            try:
                raw = httpx.get(url, cookies=cookies, timeout=15.0, follow_redirects=True).text or ""
            except httpx.TransportError:
                raw = ""
        if MARKER in raw:
            out.append((f"{name} (raw)", vectors.around(raw), vectors.matched(dom)))
        else:
            out.append((f"{name} (dom)", vectors.around(dom), vectors.matched(dom)))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/")
    ap.add_argument("--param", default="search")
    ap.add_argument("--base", action="append", metavar="KEY=VALUE", default=[])
    ap.add_argument("--source", choices=[s.name for s in vectors.SOURCES])
    ap.add_argument("--context", choices=list(vectors.BREAKOUTS))
    ap.add_argument("--payload", metavar="MARKUP", help="exact breakout markup to fire; {js} is replaced by --js")
    ap.add_argument("--js", default=vectors.ALERT)
    ap.add_argument("--form-view", metavar="PATH")
    ap.add_argument("--form-field", action="append", metavar="KEY=VALUE", default=[])
    ap.add_argument("--submit", default="button[type=submit]")
    ap.add_argument("--click", metavar="SELECTOR")
    ap.add_argument("--expect-attr", metavar="SELECTOR", help="oracle: hit when this element's attribute contains --js instead of a fired dialog")
    ap.add_argument("--expect-attr-name", default="onclick")
    ap.add_argument("--headful", action="store_true")
    args = ap.parse_args()

    lab = origin(args.url)
    base = kv(args.base)

    def _click(page):
        try:
            page.click(args.click, timeout=2000)
        except Exception:
            pass

    after = _click if args.click else None
    probes: list[tuple[str, str]] = []
    with launch(lab, session=args.session, headless=not args.headful) as browser:
        hit = _form(browser, args, after) if args.form_view else _search(browser, args, base, after, probes)

    if hit is not None:
        print("source:  ", hit.source)
        print("context: ", hit.context)
        print("payload: ", hit.payload)
        print("url:     ", hit.url)
        return

    if not probes:
        sys.exit("no payload fired; check --path / --param / --source / --form-view")
    print("no payload fired — raw reflection (classify, then craft with --context/--payload):\n")
    for label, snippets, guesses in _reflection(lab, args, base, probes):
        print(f"[{label}]  likely context: {', '.join(guesses) or '(none matched)'}")
        for s in snippets or ["(marker not reflected)"]:
            print(f"    …{s}…")
        print()


if __name__ == "__main__":
    main()
