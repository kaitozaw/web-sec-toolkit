# Reflected XSS into attribute with angle brackets HTML-encoded

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-attribute-angle-brackets-html-encoded

## Exploit

1. `python portswigger/labs/xss/reflected-attribute-angle-brackets-encoded/solve.py <lab-url>`
2. Load the printed URL in the lab browser; the search input autofocuses and `onfocus` fires on load.
