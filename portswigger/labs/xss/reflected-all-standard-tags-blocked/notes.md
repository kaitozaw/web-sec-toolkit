# Reflected XSS into HTML context with all standard tags blocked

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-html-context-with-all-standard-tags-blocked

## Exploit

1. `python portswigger/labs/xss/reflected-all-standard-tags-blocked/solve.py <lab-url>`
2. Load the printed URL in the lab browser; the `#x` fragment focuses the custom tag and fires on load.
