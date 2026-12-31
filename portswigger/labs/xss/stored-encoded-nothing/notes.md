# Stored XSS into HTML context with nothing encoded

https://portswigger.net/web-security/cross-site-scripting/stored/lab-html-context-nothing-encoded

## Exploit

1. `python -m lib.xss.fire <lab-url> --param comment --form-view '/post?postId=1' --form-field name=x --form-field email=x@x.com --form-field website=https://x.net`
2. The script posts the comment; open any post page in the lab browser to see it fire.
