# CSRF

`driver`: logs in (needed only for token-reuse bypasses), builds the exploit page, publishes to the exploit server and delivers to the victim.

```
python -m lib.csrf.driver <lab-url> <exploit-url> --bypass <name>
```
Delivers on run; the lab solves itself. `--field KEY=VALUE` (repeatable) sets the
forged form fields (default `email=attacker@evil-user.net`), `--no-deliver` only stores,
`--payload '<html>'` ships a fully custom body.

## Pick the bypass — probe `/my-account/change-email` in Repeater

| Observation                                              | Bypass        |
|----------------------------------------------------------|---------------|
| drop `csrf` param → still accepted                       | `missing`     |
| change method POST→GET (no token) → accepted             | `method`      |
| token from another session/account → accepted            | `reuse`       |
| token rejected only when `csrfKey` cookie changes        | `cookie-key`  |
| body `csrf` only checked against the `csrf` **cookie**   | `cookie-dup`  |
| no token; SameSite only; GET accepted via `_method=POST` | `method-override` |
| no token; Referer checked only when present              | `referer-absent` |
| no token; Referer check passes if it *contains* the domain | `referer-broken` |

- `reuse` / `cookie-key` log in as `wiener:peter` (`--login USER PASS`) to grab a valid
  token from `--token-path`; `cookie-key` also reuses its paired `--cookie-name` (`csrfKey`).
- `cookie-key` / `cookie-dup` need a cookie-injection gadget: a search function that
  reflects its input into `Set-Cookie`. The driver injects via
  `?search=test%0d%0aSet-Cookie:%20<name>=<value>%3b%20SameSite=None`, then auto-submits
  on the `<img onerror>`. Override the gadget with `--payload` if the sink differs.
- Non-default form: `--action <path>`, `--token-name <name>`, `--cookie-name <name>`.

## SameSite restrictions — no token, SameSite is the only defence

The exploit is a top-level navigation (`document.location`), built as `bypasses.Nav`.

| Cookie SameSite | Gadget                                              | Vector |
|-----------------|-----------------------------------------------------|--------|
| Lax (default)   | endpoint accepts `_method=POST` on a GET            | `method-override` bypass — top-level GET carries the Lax cookie |
| Strict          | an on-site client-side redirect (e.g. comment-confirmation reflects `postId` into `location`) | navigate to the gadget with a path-traversal `postId`; the same-site redirect carries the Strict cookie |
| Strict          | a sibling host (`cms-…`) with reflected XSS + token-less WebSocket | XSS on the sibling runs a cross-site WebSocket hijack; same-site, so the Strict cookie is sent |

- `method-override`: thin solve.py pins `--bypass method-override`; auto-solves on delivery.
- client-redirect / sibling-domain: lab-specific vector lives in the lab's `solve.py`
  (`bypasses.Nav(url).html()` → `--payload`). sibling-domain exfiltrates the chat history
  to Collaborator; read the victim's creds there and log in as them.

## Referer restrictions — no token, Referer is the only defence

A token-less auto-submit form plus a `<meta name="referrer">` policy on the exploit page.

| Referer check                         | Vector |
|---------------------------------------|--------|
| validated only when the header is present | `referer-absent` — `no-referrer` suppresses the header, check is skipped |
| passes if the Referer *contains* the real domain | `referer-broken` — `unsafe-url` + `history.pushState` puts the lab domain in the exploit URL's query, so it lands in the Referer |

Both are thin solve.py pinning `--bypass`; auto-solve on delivery.
