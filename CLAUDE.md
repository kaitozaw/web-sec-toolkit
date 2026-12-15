# CLAUDE.md

## Comments
No module docstrings/header comments; minimal in-code comments.

## lib design
`lib/client.py` is generic HTTP, with shared verbs (comment posting, exploit-server delivery,
a headless-browser oracle) at `lib/` root; each vuln class is a package `lib/<class>/`:
candidate registries (what to try), a *driver* looping them detect → extract → print, and
static wordlists as `data/*.json` (one value per line). A candidate is usually a plain dataclass
instance — a name, payload template(s), and a `Callable` field for the step that varies
(detect, deliver), not a subclass; subclass only when a candidate needs several coordinated
methods or its own state (`source.py`'s url + prime). A shared `Env` dataclass carries the
run environment (lab, exploit, path, session) into it. The driver auto-tries the candidates, pins one by name,
or takes a fully custom vector — each via a flag; its flags stay generic (`--path`, `--base`),
never lab-specific. Split a driver when the oracle differs (script fired vs navigation landed);
lift a shared flow into a driver once two labs need it. `solve.py` stays thin: it pins the
lab's specifics with `set_defaults`, builds the oracle/payload and calls `<module>.solve(...)`,
extends `client.base_parser()`, takes the URL as a CLI arg (`Target.from_url`), auto-grabs
cookies (`target.grab_cookie`). Keep `lib` generic: a lab-specific exploit lives in its
`solve.py` payload and extra `notes.md` steps, never as branches in shared code.

## Naming
Name a lab dir from the vulnerability's distinguishing feature, not the page title, so
siblings sort together: `<class>-<trait>-<detail>` (trait = defence/mechanism, detail = its
specifics). Labs differing only by sink: append `-1`/`-2`, disambiguate in each notes.md title.

## playbooks
Each class gets a terse `playbooks/<class>.md`: the triage flow with commands — auto run,
diagnose the blocker from the raw response, then the manual knob per case. What to run, not why.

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
