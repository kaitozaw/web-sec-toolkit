# web-sec-toolkit

Scripts for solving [PortSwigger](https://portswigger.net/web-security) labs
(BSCP prep) — standing in for Burp automation. Labs are authorized per-user
training targets.

```bash
python -m venv .venv && source .venv/bin/activate && pip install -e .
python portswigger/labs/<class>/<lab>/solve.py <lab-url>
```
