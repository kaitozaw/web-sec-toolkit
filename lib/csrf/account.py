from __future__ import annotations

import re
import sys

import httpx

_CSRF = re.compile(r'name=["\']?csrf["\']?[^>]*?value=["\']?([^"\'>\s]+)')


class Account:
    def __init__(self, base_url: str, user: str = "wiener", password: str = "peter", login_path: str = "/login", timeout: float = 15.0):
        self.client = httpx.Client(base_url=base_url, http2=False, timeout=timeout, follow_redirects=True)
        self._user = user
        self._password = password
        self._login_path = login_path

    def _token(self, html: str, where: str) -> str:
        m = _CSRF.search(html)
        if not m:
            sys.exit(f"csrf token not found at {where}")
        return m.group(1)

    def login(self) -> "Account":
        page = self.client.get(self._login_path).text
        self.client.post(self._login_path, data={
            "csrf": self._token(page, self._login_path),
            "username": self._user,
            "password": self._password,
        })
        return self

    def token(self, path: str = "/my-account") -> str:
        return self._token(self.client.get(path).text, path)

    def cookie(self, name: str) -> str | None:
        return self.client.cookies.get(name)

    def close(self) -> None:
        self.client.close()

    def __enter__(self) -> "Account":
        return self

    def __exit__(self, *exc) -> None:
        self.close()
