# DOM-based open redirection

https://portswigger.net/web-security/dom-based/open-redirection/lab-dom-open-redirection

## Exploit

1. `python -m lib.dom.scan <lab-url>/post?postId=1` — identify the source and sink.
2. Load `<lab-url>/post?postId=1&url=https://<exploit-server>/` in the lab browser.
3. Click "Back to Blog" → redirected to the exploit server; the lab is solved.
