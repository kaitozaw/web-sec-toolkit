from __future__ import annotations

from dataclasses import dataclass
from urllib.parse import urlencode


@dataclass
class Delivery:
    name: str
    blind: bool = False

    def url(self, path: str, param: str, value: str, base: dict[str, str] | None = None) -> str:
        raise NotImplementedError

    def prime(self, path: str, base: dict[str, str] | None = None) -> str | None:
        return None


class Query(Delivery):
    def url(self, path, param, value, base=None):
        params = dict(base or {})
        params[param] = value
        return f"{path}?{urlencode(params)}"


class Fragment(Delivery):
    def url(self, path, param, value, base=None):
        qs = f"?{urlencode(base)}" if base else ""
        return f"{path}{qs}#{value}"


class HashChange(Fragment):
    def prime(self, path, base=None):
        return f"{path}?{urlencode(base)}" if base else path


QUERY = Query("query")
FRAGMENT = Fragment("fragment")
HASHCHANGE = HashChange("hashchange", blind=True)

CANDIDATES = [QUERY, FRAGMENT]
ALL = [QUERY, FRAGMENT, HASHCHANGE]
