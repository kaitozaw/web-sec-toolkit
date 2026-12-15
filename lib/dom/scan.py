from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urljoin, urlparse

import httpx

from ..client import base_parser

TIMEOUT = 15.0

_DATA = Path(__file__).parent / "data"


@dataclass
class Source:
    name: str
    pattern: str


@dataclass
class Sink:
    name: str
    pattern: str
    exploit: str


@dataclass
class Hit:
    kind: str
    name: str
    file: str
    line: int
    text: str
    exploit: str = ""


SOURCES = [Source(**s) for s in json.loads((_DATA / "sources.json").read_text())]
SINKS = [Sink(**s) for s in json.loads((_DATA / "sinks.json").read_text())]

_SOURCES = [(s, re.compile(s.pattern)) for s in SOURCES]
_SINKS = [(s, re.compile(s.pattern)) for s in SINKS]
_SCRIPT_SRC = re.compile(r"""<script\b[^>]*\bsrc=["']?([^"'> ]+)""", re.I)


def arg_parser() -> argparse.ArgumentParser:
    return argparse.ArgumentParser(parents=[base_parser()])


def _fetch(url, cookies) -> str:
    try:
        resp = httpx.get(url, cookies=cookies, timeout=TIMEOUT, follow_redirects=True)
        return resp.text or ""
    except httpx.TransportError:
        return ""


def _files(args: argparse.Namespace) -> list[tuple[str, str]]:
    cookies = {"session": args.session} if args.session else None
    page = _fetch(args.url, cookies)
    files = [(urlparse(args.url).path or "/(page)", page)]
    seen: set[str] = set()
    for m in _SCRIPT_SRC.finditer(page):
        src = urljoin(args.url, m.group(1))
        if src in seen:
            continue
        seen.add(src)
        body = _fetch(src, cookies)
        if body:
            files.append((urlparse(src).path.rsplit("/", 1)[-1] or src, body))
    return files


def scan(args: argparse.Namespace) -> list[Hit]:
    hits: list[Hit] = []
    for name, body in _files(args):
        for line_no, line in enumerate(body.splitlines(), 1):
            text = line.strip()[:120]
            for src, rx in _SOURCES:
                if rx.search(line):
                    hits.append(Hit("source", src.name, name, line_no, text))
            for snk, rx in _SINKS:
                if rx.search(line):
                    hits.append(Hit("sink", snk.name, name, line_no, text, snk.exploit))
    return hits


def report(hits: list[Hit]) -> None:
    if not hits:
        sys.exit("no DOM sources/sinks matched; check the URL / --session")
    sources = [h for h in hits if h.kind == "source"]
    sinks = [h for h in hits if h.kind == "sink"]
    if sources:
        print("SOURCES")
        for name in dict.fromkeys(h.name for h in sources):
            for h in (x for x in sources if x.name == name):
                print(f"  {h.name:16} {h.file}:{h.line}  | {h.text}")
    if sinks:
        print("\nSINKS")
        for name in dict.fromkeys(h.name for h in sinks):
            group = [h for h in sinks if h.name == name]
            print(f"  {name}  -> {group[0].exploit}")
            for h in group:
                print(f"    {h.file}:{h.line}  | {h.text}")


def main() -> None:
    report(scan(arg_parser().parse_args()))


if __name__ == "__main__":
    main()
