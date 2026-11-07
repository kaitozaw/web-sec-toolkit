# CLAUDE.md

## Comment policy

- No module-level docstrings or header comments.
- Keep in-code comments to a minimum.

## Lab workflow

1. `mkdir -p portswigger/labs/<lab>` and copy both templates into it.
2. In `solve.py`: pick the dialect and wire the oracle (`ask`) to the lab's
   truth signal. Reuse `blind.*` for length/char search.
   - For SQLi labs, keep DB-specific SQL out of `solve.py`: every dialect
     difference (sleep function, stacked vs inline, cast/error syntax, leak
     regex, etc.) lives on `Dialect` in `lib/dialects.py`, so swapping `DIALECT`
     retargets the solve. If a technique can't work on a DB, make that field
     `None` and have `solve.py` exit with a clear message rather than emitting a
     broken payload.
3. Take the lab URL as a CLI arg (`Target.from_url`); derive host from it and,
   where possible, auto-grab needed cookies (`target.grab_cookie`) instead of
   hardcoding them. Keep manual overrides as optional flags.
4. Run `python portswigger/labs/<lab>/solve.py <lab-url>` and act on the result.
5. Record the result in `notes.md`.

## notes.md format

Lab title, URL, and the final exploit steps only — a few numbered lines, enough
to reproduce the solve and nothing more. No scratch work, theory, or dead ends.

```
# <Lab title>

<lab URL>

## Exploit

1. python portswigger/labs/<lab>/solve.py <lab-url>
2. <what to do with the recovered value>
```
