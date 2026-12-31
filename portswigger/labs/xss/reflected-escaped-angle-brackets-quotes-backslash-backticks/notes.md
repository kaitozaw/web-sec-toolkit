# Reflected XSS into a template literal with angle brackets, single, double quotes, backslash and backticks Unicode-escaped

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-javascript-template-literal-angle-brackets-single-double-quotes-backslash-backticks-escaped

## Exploit

1. `python -m lib.xss.fire <lab-url>`
2. Load the printed URL in the lab browser.
