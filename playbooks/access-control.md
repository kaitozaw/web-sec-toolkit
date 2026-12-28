# Access control

For each endpoint, replay the request in Burp Repeater from a weaker context (low-priv /
logged out), swapping one thing at a time — URL, parameter, method, header — and watch
whether it still works. Harvest any IDs you can (usernames, GUIDs) as you go.

```
higher-privilege action      → Vertical
another user's same resource → Horizontal
action split across requests  → Multi-step
guard looks at the Referer    → Referer-based
```

## Vertical — reach a higher-privilege function

### Unprotected functionality

Sign: a privileged function exists but the only control is that it isn't linked for ordinary
users.

- Check `GET /robots.txt`, then browse any disclosed privileged path.
- Unpredictable URL — the path is random but leaked in client code; grep the HTML / JS of
  normal pages for it (`admin`, `href`, fetch URLs), then browse it directly.

### Parameter-based access control methods

Sign: your role is carried in something the client sends — a cookie, hidden field, or param
(`Admin=true`, `roleid`, `isAdmin`, `role=user`).

- Replay a request to the protected page adding/flipping the role token to a privileged value.
- Role settable via profile — a request you *can* make returns your role token; add it to
  that request's body set to a privileged value, then retry the protected page.

### Broken access control from platform misconfiguration

Sign: a front-end/proxy enforces the rule by URL or HTTP method, not the app itself.

- URL override headers — request an allowed path with `X-Original-URL` (or `X-Rewrite-URL`)
  set to the restricted one; if honoured, the real query string still applies.
- Method-based — replay a restricted request with a changed method: `POST`→`GET` (params to
  query string), or an arbitrary verb (`POSTX`) if only the exact method is blocked.

### Broken access control from URL-matching discrepancies

Sign: the rule matches the path literally, but the app/framework normalises it differently.
(No lab — probe by hand.) Try variants that hit the same handler but dodge the matcher:

- trailing slash or its absence: `/admin` vs `/admin/`
- case: `/ADMIN`, `/Admin`
- extension / default doc: `/admin/`→`/admin/index.html`; Spring `/admin;/`
- path params / traversal: `/admin%2f`, `/%2e/admin`, `/./admin`
- capitalisation the framework folds but the proxy doesn't.

## Horizontal — reach another user's resource

### Parameter-based access control methods

Sign: the resource/user is chosen by an identifier you supply — in a query/body param, or
in the path or filename (IDOR) — with no ownership check.

- Swap or decrement/increment the identifier to another user's and read the response.
- Unpredictable id — the target's id is a GUID; harvest it elsewhere first (author link,
  comment, page source), then use it.
- Data leakage in redirect — the swap 302-redirects away, but the **response body still
  contains** the victim's data; read the body of the redirect in Repeater.

## Multi-step process

Sign: a privileged action takes several requests (load form → confirm) and only the *first*
step checks privilege.

- Capture the whole flow, then replay only the final state-changing request (the confirm
  POST). If that step skips the check, it succeeds.

## Referer-based

Sign: a request is allowed purely because the `Referer` points at a page you are permitted
to load (the one the action is launched from).

- Replay the request with a `Referer` set to that page — if accepted, the only guard was
  the header.
