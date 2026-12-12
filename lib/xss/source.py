from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import quote, urlencode


@dataclass
class Source:
    name: str
    blind: bool = False
    auto: bool = True
    fragment: str = ""

    def url(self, path: str, param: str, value: str, base: dict[str, str] | None = None) -> str:
        raise NotImplementedError

    def prime(self, path: str, base: dict[str, str] | None = None) -> str | None:
        return None


class Query(Source):
    def url(self, path, param, value, base=None):
        params = dict(base or {})
        params[param] = value
        url = f"{path}?{urlencode(params, quote_via=quote)}"
        return f"{url}#{self.fragment}" if self.fragment else url


class Fragment(Source):
    def url(self, path, param, value, base=None):
        qs = f"?{urlencode(base, quote_via=quote)}" if base else ""
        return f"{path}{qs}#{value}"


class HashChange(Fragment):
    def prime(self, path, base=None):
        return f"{path}?{urlencode(base)}" if base else path


QUERY = Query("query")
FRAGMENT = Fragment("fragment")
QUERY_FOCUS = Query("query-focus", fragment="x")
HASHCHANGE = HashChange("hashchange", blind=True, auto=False)

ALL = [QUERY, FRAGMENT, QUERY_FOCUS, HASHCHANGE]
CANDIDATES = [s for s in ALL if s.auto]
