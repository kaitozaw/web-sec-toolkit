from __future__ import annotations

import argparse
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

import httpx

from ..client import base_parser

MARKER = "xSsPr0be9"
WORKERS = 10
TIMEOUT = 15.0
RETRIES = 2

TAGS = [
    "a", "abbr", "acronym", "address", "applet", "area", "article", "aside", "audio",
    "b", "base", "bdi", "bdo", "big", "blink", "blockquote", "body", "br", "button",
    "canvas", "caption", "center", "cite", "code", "col", "colgroup", "command",
    "content", "data", "datalist", "dd", "del", "details", "dfn", "dialog", "dir",
    "div", "dl", "dt", "element", "em", "embed", "fieldset", "figcaption", "figure",
    "font", "footer", "form", "frame", "frameset", "h1", "head", "header", "hgroup",
    "hr", "html", "i", "iframe", "image", "img", "input", "ins", "kbd", "keygen",
    "label", "legend", "li", "link", "listing", "main", "map", "mark", "marquee",
    "menu", "menuitem", "meta", "meter", "multicol", "nav", "nextid", "nobr",
    "noembed", "noframes", "noscript", "object", "ol", "optgroup", "option", "output",
    "p", "param", "picture", "plaintext", "pre", "progress", "q", "rb", "rp", "rt",
    "rtc", "ruby", "s", "samp", "script", "section", "select", "shadow", "slot",
    "small", "source", "spacer", "span", "strike", "strong", "style", "sub", "summary",
    "sup", "svg", "animate", "animatemotion", "animatetransform", "set", "table",
    "tbody", "td", "template", "textarea", "tfoot", "th", "thead", "time", "title",
    "tr", "track", "tt", "u", "ul", "var", "video", "wbr", "xmp",
]

EVENTS = [
    "onafterprint", "onanimationcancel", "onanimationend", "onanimationiteration",
    "onanimationstart", "onauxclick", "onbeforecopy", "onbeforecut", "onbeforeinput",
    "onbeforematch", "onbeforepaste", "onbeforeprint", "onbeforetoggle",
    "onbeforeunload", "onbegin", "onblur", "oncancel", "oncanplay", "oncanplaythrough",
    "onchange", "onclick", "onclose", "oncommand", "oncontentvisibilityautostatechange",
    "oncontextmenu", "oncopy", "oncuechange", "oncut", "ondblclick", "ondrag",
    "ondragend", "ondragenter", "ondragexit", "ondragleave", "ondragover",
    "ondragstart", "ondrop", "ondurationchange", "onend", "onended", "onerror",
    "onfocus", "onfocusin", "onfocusout", "onformdata", "onfullscreenchange",
    "ongesturechange", "ongestureend", "ongesturestart", "ongotpointercapture",
    "onhashchange", "oninput", "oninvalid", "onkeydown", "onkeypress", "onkeyup",
    "onload", "onloadeddata", "onloadedmetadata", "onloadstart", "onlocation",
    "onlostpointercapture", "onmessage", "onmousedown", "onmouseenter", "onmouseleave",
    "onmousemove", "onmouseout", "onmouseover", "onmouseup", "onmousewheel",
    "onmozfullscreenchange", "onpagehide", "onpagereveal", "onpageshow", "onpageswap",
    "onpaste", "onpause", "onplay", "onplaying", "onpointercancel", "onpointerdown",
    "onpointerenter", "onpointerleave", "onpointermove", "onpointerout",
    "onpointerover", "onpointerrawupdate", "onpointerup", "onpopstate", "onprogress",
    "onpromptaction", "onpromptdismiss", "onratechange", "onrepeat", "onreset",
    "onresize", "onscroll", "onscrollend", "onscrollsnapchange", "onscrollsnapchanging",
    "onsearch", "onsecuritypolicyviolation", "onseeked", "onseeking", "onselect",
    "onselectionchange", "onselectstart", "onslotchange", "onstream", "onsubmit",
    "onsuspend", "ontimeupdate", "ontoggle", "ontouchcancel", "ontouchend",
    "ontouchmove", "ontouchstart", "ontransitioncancel", "ontransitionend",
    "ontransitionrun", "ontransitionstart", "onunhandledrejection", "onunload",
    "onvalidationstatuschange", "onvolumechange", "onwaiting", "onwebkitanimationend",
    "onwebkitanimationiteration", "onwebkitanimationstart", "onwebkitfullscreenchange",
    "onwebkitmouseforcechanged", "onwebkitmouseforcedown", "onwebkitmouseforceup",
    "onwebkitmouseforcewillbegin", "onwebkitneedkey",
    "onwebkitplaybacktargetavailabilitychanged", "onwebkitpresentationmodechanged",
    "onwebkittransitionend", "onwebkitwillrevealbottom", "onwheel",
]


def _base_url(url: str) -> str:
    p = urlparse(url if "//" in url else f"//{url}")
    return f"{p.scheme or 'https'}://{p.netloc}"


# The lab throttles concurrent requests on a shared connection, so each probe
# gets its own short-lived HTTP/1.1 client and WORKERS is kept modest.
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


def arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(parents=[base_parser()])
    ap.add_argument("--path", default="/")
    ap.add_argument("--param", default="search")
    ap.add_argument("--event-tag", help="tag used to probe event handlers (default: first allowed tag)")
    return ap


def solve(args: argparse.Namespace) -> tuple[list[str], str | None, list[str]]:
    base = _base_url(args.url)
    cookies = {"session": args.session} if args.session else None
    tags = allowed_tags(base, cookies, args.path, args.param)
    tag = args.event_tag or (tags[0] if tags else None)
    events = allowed_events(base, cookies, args.path, args.param, tag) if tag else []
    return tags, tag, events


def report(result: tuple[list[str], str | None, list[str]]) -> None:
    tags, tag, events = result
    if not tags:
        sys.exit("no tags allowed; check --path / --param (reflection point)")
    print("allowed tags:  ", ", ".join(tags))
    print(f"allowed events (on <{tag}>):", ", ".join(events) if events else "(none)")


def main() -> None:
    report(solve(arg_parser().parse_args()))


if __name__ == "__main__":
    main()
