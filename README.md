# web-sec-toolkit

Custom scripts for solving [PortSwigger Web Security Academy](https://portswigger.net/web-security)
labs while studying for **BSCP**. The scripts stand in for Burp Intruder /
automation, which Community Edition does not provide. Labs are isolated,
per-user training instances — authorized practice targets.

## Setup (once)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .          # installs httpx and makes `import lib` work from anywhere
```

`-e` is an *editable* install: edits to `lib/` take effect immediately, no
reinstall needed.

## Start a lab

```bash
mkdir -p portswigger/labs/<lab-name>
cp templates/solve.py portswigger/labs/<lab-name>/solve.py
cp templates/notes.md  portswigger/labs/<lab-name>/notes.md
# fill the TODOs in solve.py, then:
python portswigger/labs/<lab-name>/solve.py
```

## Layout

```
lib/            shared, DB-agnostic toolkit
  client.py     httpx wrapper (HTTP/2, session cookie, raw-cookie injection)
  dialects.py   Oracle / MSSQL / PostgreSQL / MySQL syntax differences
  blind.py      boolean-oracle abstraction + binary-search extraction
templates/      copy these to start a lab
portswigger/labs/<lab>/   per-lab solve.py + notes.md
```

## Design

Most blind labs reduce to a single **boolean oracle**: "is this condition true?"
Only that oracle changes per lab (a 500-vs-200 error, a response-body
difference, a time delay). The length-finding and per-character binary-search
extraction in `blind.py` are shared across every lab and DB; per-DB syntax lives
in `dialects.py`. Binary search on ASCII recovers each character in ~7 requests
instead of brute-forcing the charset.
