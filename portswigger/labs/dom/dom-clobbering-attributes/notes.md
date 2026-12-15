# Clobbering DOM attributes to bypass HTML filters

https://portswigger.net/web-security/dom-based/dom-clobbering/lab-dom-clobbering-attributes-to-bypass-html-filters

## Exploit

1. `python portswigger/labs/dom/dom-clobbering-attributes/solve.py <lab-url> <exploit-url> --path '/post?postId=<n>'`
2. The script posts the clobbering comment to that post and delivers the `#x` iframe; the lab is solved.
