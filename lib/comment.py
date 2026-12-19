from __future__ import annotations

import re
import sys

from .client import Target

_CSRF = re.compile(r'name="csrf"[^>]*?value="([^"]+)"')
_POSTID = re.compile(r'name="postId"[^>]*?value="([^"]+)"')


def post(
    url: str,
    payload: str,
    *,
    path: str = "/post?postId=1",
    session: str | None = None,
    name: str = "x",
    email: str = "x@x.net",
    website: str = "https://x.net",
    avatar: tuple[str, bytes, str] | None = None,
) -> str:
    with Target.from_url(url, session=session, http2=False) as target:
        if not target._session:
            target._session = target.grab_cookie("session")
        page = target.get(path).text
        csrf, post_id = _CSRF.search(page), _POSTID.search(page)
        if not csrf or not post_id:
            sys.exit("comment form not found (csrf/postId); check --path")
        data = {
            "csrf": csrf.group(1),
            "postId": post_id.group(1),
            "comment": payload,
            "name": name,
            "email": email,
            "website": website,
        }
        extra = {"files": {"avatar": avatar}} if avatar else {}
        resp = target.post("/post/comment", data=data, **extra)
        if resp.status_code not in (200, 302):
            sys.exit(f"comment rejected (HTTP {resp.status_code})")
    return path
