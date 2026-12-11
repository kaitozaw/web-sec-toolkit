# Stored XSS into anchor href attribute with double quotes HTML-encoded

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-href-attribute-double-quotes-html-encoded

## Exploit

1. `python portswigger/labs/xss/stored-encoded-href-double-quotes/solve.py <lab-url>`
2. The script posts a comment with `javascript:alert(1)` in the Website field; open any post page in the lab browser and click the comment author's name to fire.
