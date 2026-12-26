# CLAUDE.md

## Comments
No module docstrings/header comments; minimal in-code comments.

## lib design
`lib/client.py` is generic HTTP; cross-class verbs (comment posting, exploit-server
delivery, a headless-browser oracle) live at `lib/` root. Each vuln class is a package
`lib/<class>/`:
- `vectors.py` — the payloads as plain string templates (one `{…}`-holed string per
  technique), a few tiny shared string helpers, and a one-line `send()` that issues the
  request and returns `resp.text`. No dataclass registries, no `Env`. A `data/*.json`
  wordlist (one value per line) or a candidate list only when the class truly iterates
  many variants (e.g. sqli dialects, dom source/sink lists); otherwise flat templates.
- one thin module per technique/oracle (`probe.py`, `retrieve.py`, `oob.py`, …): a
  `main()` that extends `client.base_parser()`, builds the payload from `vectors`, and
  prints the raw response — no extraction/pretty-printing; the human reads it. Extract
  only when the answer isn't legible in a single response (e.g. a table assembled over
  many requests). Run as `python -m lib.<class>.<module> <lab-url> [flags]`.

Flags stay generic and fully defaulted (`--path`, `--file`, `--body`, `--tag`, …); the
lab's real request is pasted in by overriding them, never hard-coded in shared code. Split
modules by technique/oracle rather than branching one driver; lift a shared flow into
`vectors`/a module once two labs need it. A lab-specific exploit lives in its `notes.md`
command (overridden flags), never as a branch in shared code.

## playbooks
Each class gets a terse `playbooks/<class>.md` as a decision tree: run `probe` first, read
the raw response, branch on what you see; each branch gives the full command(s) with every
flag spelled out at its default, to copy-paste and edit (path/body/tag/file) to match the
lab. What to run, not why.

## labs
No `solve.py`. Each lab folder holds `notes.md` only; its steps invoke the class's modules
directly with `python -m lib.<class>.<module>`.

### Naming
Name a lab dir from the vulnerability's distinguishing feature, not the page title, so
siblings sort together: `<class>-<trait>-<detail>` (trait = the real axis, e.g.
`non-blind`/`blind`; detail = its specifics). Labs differing only by sink: append `-1`/`-2`.

### notes.md
Title (the official PortSwigger lab page title, verbatim), URL, and the final numbered
steps only. When one lab dir covers several variants, list each URL and use the shared
generic title. When the printed URL fires on load, use step 2 verbatim: `Load the printed
URL in the lab browser.` Only deviate for a genuine extra action (exploit-server delivery,
building a URL, clicking, commenting, reading a Collaborator hit).

```
# <Lab title — verbatim from the lab page>

<lab URL>

## Exploit

1. python -m lib.<class>.<module> <lab-url> [flags]
2. <what to do with the recovered value>
```
