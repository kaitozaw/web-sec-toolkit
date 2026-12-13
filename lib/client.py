from __future__ import annotations

import argparse
import time
from urllib.parse import urlparse

import httpx


def base_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("url")
    ap.add_argument("--session")
    return ap


def kv(pairs: list[str] | None) -> dict[str, str]:
    return dict(p.split("=", 1) for p in (pairs or []))


def host(url: str) -> str:
    return urlparse(url if "//" in url else f"//{url}").netloc


def origin(url: str) -> str:
    return f"https://{host(url)}"


class Target:
    def __init__(self, base_url: str, session: str | None = None, timeout: float = 15.0, http2: bool = True, retries: int = 3):
        self.base_url = base_url
        self._session = session
        self._retries = retries
        self.client = httpx.Client(
            base_url=self.base_url,
            http2=http2,
            timeout=timeout,
            follow_redirects=False,
        )

    @classmethod
    def from_url(cls, url: str, **kw) -> "Target":
        return cls(origin(url), **kw)

    def grab_cookie(self, name: str, path: str = "/") -> str | None:
        resp = self.client.get(path)
        return resp.cookies.get(name)

    def _cookie_header(self, inject: dict[str, str] | None) -> str:
        parts: list[str] = []
        if self._session:
            parts.append(f"session={self._session}")
        for name, value in (inject or {}).items():
            parts.append(f"{name}={value.replace(';', '%3B')}")
        return "; ".join(parts)

    def get(self, path: str = "/", *, inject: dict[str, str] | None = None, **kw) -> httpx.Response:
        headers = dict(kw.pop("headers", {}))
        if self._session or inject:
            headers["Cookie"] = self._cookie_header(inject)
        for attempt in range(self._retries + 1):
            try:
                return self.client.get(path, headers=headers, **kw)
            except httpx.TransportError:
                if attempt == self._retries:
                    raise
                time.sleep(0.5 * (attempt + 1))

    def post(self, path: str = "/", *, content: str | bytes | None = None, inject: dict[str, str] | None = None, **kw) -> httpx.Response:
        headers = dict(kw.pop("headers", {}))
        if self._session or inject:
            headers["Cookie"] = self._cookie_header(inject)
        for attempt in range(self._retries + 1):
            try:
                return self.client.post(path, content=content, headers=headers, **kw)
            except httpx.TransportError:
                if attempt == self._retries:
                    raise
                time.sleep(0.5 * (attempt + 1))

    def close(self) -> None:
        self.client.close()

    def __enter__(self) -> "Target":
        return self

    def __exit__(self, *exc) -> None:
        self.close()
