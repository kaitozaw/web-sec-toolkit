# Reflected XSS in canonical link tag

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-canonical-link-tag

## Exploit

1. `python portswigger/labs/xss/reflected-encoded-angle-brackets-double-quotes/solve.py <lab-url>`
2. Load the printed URL in the lab browser and press the access key to fire the injected `onclick` (`ALT+SHIFT+X` on Windows/Linux, `CTRL+ALT+X` on macOS Chrome).
