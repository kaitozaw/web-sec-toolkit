# web-sec-toolkit

Scripts for solving [PortSwigger](https://portswigger.net/web-security) labs
(BSCP prep) — standing in for Burp automation. Labs are authorized per-user
training targets.

```bash
python -m venv .venv && source .venv/bin/activate && pip install -e .
python -m playwright install chromium
python portswigger/labs/<class>/<lab>/solve.py <lab-url>
```

DOM XSS labs drive a headless Chromium (via Playwright) to detect payload
execution, so `playwright install chromium` fetches the browser itself — pip
installs only the Python bindings.

Out-of-band labs need an external OAST listener whose hostname is passed to the
lab's `solve.py`. PortSwigger's OOB labs firewall all OAST except Burp
Collaborator's default public server, so they require Burp Suite Professional
(interactsh and other servers are blocked).
