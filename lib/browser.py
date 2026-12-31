from __future__ import annotations

from contextlib import contextmanager
from typing import Iterator

from playwright.sync_api import sync_playwright

from .client import host

_HOOK = """
window.__xss = false;
const fire = () => { window.__xss = true; };
for (const name of ['alert', 'print', 'confirm', 'prompt']) {
    window[name] = fire;
}
"""

_ATTR = """
([sel, attr, needle]) => [...document.querySelectorAll(sel)]
    .some(e => (e.getAttribute(attr) || '').includes(needle))
"""


class Browser:
    def __init__(self, page, session: str | None = None):
        self.page = page
        self._session = session

    def fired(self, url: str, *, wait: float = 1.5, after=None, prime: str | None = None) -> bool:
        if prime is not None:
            self.page.goto(prime, wait_until="load")
        self.page.goto(url, wait_until="load")
        if after is not None:
            after(self.page)
        self.page.wait_for_timeout(int(wait * 1000))
        for frame in self.page.frames:
            try:
                if frame.evaluate("window.__xss === true"):
                    return True
            except Exception:
                continue
        return False

    def landed(self, url: str, origin: str, *, wait: float = 1.5, after=None) -> bool:
        self.page.goto(url, wait_until="load")
        if after is not None:
            after(self.page)
        self.page.wait_for_timeout(int(wait * 1000))
        return self.page.url.startswith(origin)

    def attr_fired(self, url: str, selector: str, attr: str, needle: str, *,
                   wait: float = 1.5, after=None, prime: str | None = None) -> bool:
        if prime is not None:
            self.page.goto(prime, wait_until="load")
        self.page.goto(url, wait_until="load")
        if after is not None:
            after(self.page)
        self.page.wait_for_timeout(int(wait * 1000))
        return bool(self.page.evaluate(_ATTR, [selector, attr, needle]))

    def form_attr_fired(self, view: str, fields: dict[str, str], submit: str,
                        selector: str, attr: str, needle: str, *, wait: float = 1.5, after=None) -> bool:
        self.page.goto(view, wait_until="load")
        for selector_, value in fields.items():
            self.page.fill(selector_, value)
        self.page.click(submit)
        self.page.wait_for_timeout(int(wait * 1000))
        self.page.goto(view, wait_until="load")
        if after is not None:
            after(self.page)
        self.page.wait_for_timeout(int(wait * 1000))
        return bool(self.page.evaluate(_ATTR, [selector, attr, needle]))

    def dom(self, url: str, *, wait: float = 1.0) -> str:
        self.page.goto(url, wait_until="load")
        self.page.wait_for_timeout(int(wait * 1000))
        return self.page.content()

    def form_fired(self, view: str, fields: dict[str, str], submit: str, *, wait: float = 1.5, after=None) -> bool:
        self.page.goto(view, wait_until="load")
        for selector, value in fields.items():
            self.page.fill(selector, value)
        self.page.click(submit)
        self.page.wait_for_timeout(int(wait * 1000))
        self.page.goto(view, wait_until="load")
        if after is not None:
            after(self.page)
        self.page.wait_for_timeout(int(wait * 1000))
        return bool(self.page.evaluate("window.__xss === true"))


@contextmanager
def launch(base_url: str, session: str | None = None, headless: bool = True) -> Iterator[Browser]:
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=headless)
        context = browser.new_context(base_url=base_url)
        if session:
            context.add_cookies([{
                "name": "session", "value": session,
                "domain": host(base_url), "path": "/",
            }])
        context.add_init_script(_HOOK)
        page = context.new_page()
        page.on("dialog", lambda d: d.dismiss())
        try:
            yield Browser(page, session)
        finally:
            browser.close()
