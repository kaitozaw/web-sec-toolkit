# CLAUDE.md

## Comments
No module docstrings/header comments; minimal in-code comments.

## Design
`lib/` holds reusable, generic machinery (`lib/client.py`; per-class packages like
`lib/sqli/`, `lib/xss/`); each `solve.py` is thin and lab-specific. A lab defines an
*oracle* (one probe function) and hands it to a `lib` *driver* (`<module>.solve(...)`)
that runs detect → extract → print. Parsers extend `client.base_parser()`; take the
URL as a CLI arg (`Target.from_url`) and auto-grab cookies (`target.grab_cookie`).
Lift a shared flow into a `lib` driver once two labs need it. Keep `lib` generic: a
lab-specific exploit lives in its `solve.py` payload, and any manual, lab-specific
action goes in extra `notes.md` steps — never as special-case branches in shared code.

## Naming
Name a lab dir structurally, from the vulnerability's distinguishing feature — not the
page title — so siblings sort together: `<class>-<trait>-<detail>`. For filter labs
`<trait>` is the defence (`blocked`/`encoded`/`escaped`) and `<detail>` the characters
it stops; for exploit labs, the achieved result (e.g. `exploit-steal-cookies`). When
two labs differ only by sink, append `-1`/`-2` and let each notes.md title disambiguate.

## SQLi
All DB-specific SQL lives on `Dialect` (`lib/sqli/dialects.py`), never in `solve.py`;
unsupported technique → field `None` → exit cleanly. Dialect auto-detected from
`CANDIDATES` + `dialect.fingerprint`. Channels: UNION (`union.fit`/`solve`),
boolean/time (`blind.detect`/`solve`, oracle `(dialect, condition) -> bool`), error-leak
(`error.detect`/`solve`).

## notes.md
Title, URL, and the final numbered steps only. When the printed URL fires on load, use
step 2 verbatim: `Load the printed URL in the lab browser.` Only deviate for a genuine
extra action (exploit-server delivery, building a URL, clicking, commenting).

```
# <Lab title>

<lab URL>

## Exploit

1. python portswigger/labs/<class>/<lab>/solve.py <lab-url>
2. <what to do with the recovered value>
```
