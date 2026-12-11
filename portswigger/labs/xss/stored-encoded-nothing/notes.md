# Stored XSS into HTML context with nothing encoded

https://portswigger.net/web-security/cross-site-scripting/stored/lab-html-context-nothing-encoded

## Exploit

1. `python portswigger/labs/xss/stored-encoded-nothing/solve.py <lab-url>`
2. The script posts the comment; open any post page in the lab browser to see it fire.
