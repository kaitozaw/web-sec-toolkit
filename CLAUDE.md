# CLAUDE.md

## Comments
No module docstrings/header comments; minimal in-code comments.

## Design
`lib/` holds reusable machinery (`lib/client.py` = generic; per-class packages
like `lib/sqli/`); each `solve.py` is thin and lab-specific. A lab defines an
*oracle* (one function that probes the target) and hands it to a library
*driver* (`<module>.solve(...)`) that runs detect → extract → print. Parsers
extend `client.base_parser()`. Take the URL as a CLI arg (`Target.from_url`);
auto-grab cookies (`target.grab_cookie`). Lift a shared flow into a `lib` driver
once two labs need it.

Lab dir names group by defence so sibling labs sort together:
`<class>-<defence>-<what>`, where `<defence>` is `blocked` (tag/attribute
filtering, allowlist or blocklist alike), `encoded` (HTML entity-encoding) or
`escaped` (JS backslash-escaping) — e.g. `reflected-encoded-js-string-angle-brackets`.
Keep a context token in `<what>` when it is what distinguishes two labs with the
same defence.

## SQLi
All DB-specific SQL lives on `Dialect` (`lib/sqli/dialects.py`); never in `solve.py`.
Unsupported technique → field `None` → exit cleanly. Dialect is auto-detected
from `CANDIDATES` + each `dialect.fingerprint`, never hardcoded. Channels:
- UNION → `union.fit`/`solve` (column count + reflected marker); lab gives `work(u)`.
- Boolean/time → `blind.detect`/`solve`, oracle `(dialect, condition) -> bool`.
- Error-leak → `error.detect`/`solve` (sentinel round-trip via `error_cast`+`leak_re`); lab gives `make_inject`.

## notes.md
Lab title, URL, and the final exploit steps only — a few numbered lines.
When the printed URL simply fires on load with no further action, use the
default step 2 verbatim: `Load the printed URL in the lab browser.` — no
explanation of how/why it fires. Only deviate for a genuine extra action
(exploit-server delivery, building a URL by hand, clicking a link, posting a
comment).

```
# <Lab title>

<lab URL>

## Exploit

1. python portswigger/labs/<class>/<lab>/solve.py <lab-url>
2. <what to do with the recovered value>
```
