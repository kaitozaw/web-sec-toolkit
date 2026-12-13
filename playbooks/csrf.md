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

- `reuse` / `cookie-key` log in as `wiener:peter` (`--login USER PASS`) to grab a valid
  token from `--token-path`; `cookie-key` also reuses its paired `--cookie-name` (`csrfKey`).
- `cookie-key` / `cookie-dup` need a cookie-injection gadget: a search function that
  reflects its input into `Set-Cookie`. The driver injects via
  `?search=test%0d%0aSet-Cookie:%20<name>=<value>%3b%20SameSite=None`, then auto-submits
  on the `<img onerror>`. Override the gadget with `--payload` if the sink differs.
- Non-default form: `--action <path>`, `--token-name <name>`, `--cookie-name <name>`.
