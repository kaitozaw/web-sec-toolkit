from __future__ import annotations

import httpx


class Target:
    def __init__(self, host: str, session: str | None = None, timeout: float = 15.0):
        self.base_url = f"https://{host}"
        self._session = session
        self.client = httpx.Client(
            base_url=self.base_url,
            http2=True,
            timeout=timeout,
            follow_redirects=False,
        )

    def _cookie_header(self, inject: dict[str, str] | None) -> str:
        parts: list[str] = []
        if self._session:
            parts.append(f"session={self._session}")
        for name, value in (inject or {}).items():
            parts.append(f"{name}={value}")
        return "; ".join(parts)

    def get(self, path: str = "/", *, inject: dict[str, str] | None = None, **kw) -> httpx.Response:
        headers = dict(kw.pop("headers", {}))
        if self._session or inject:
            headers["Cookie"] = self._cookie_header(inject)
        return self.client.get(path, headers=headers, **kw)

    def close(self) -> None:
        self.client.close()

    def __enter__(self) -> "Target":
        return self

    def __exit__(self, *exc) -> None:
        self.close()
