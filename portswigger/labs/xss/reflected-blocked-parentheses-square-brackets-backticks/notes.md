# Reflected XSS in a JavaScript URL with some characters blocked

https://portswigger.net/web-security/cross-site-scripting/contexts/lab-javascript-url-some-characters-blocked

## Exploit

1. `python -m lib.xss.fire <lab-url> --path /post --base postId=1 --context js-url --click 'text=Back to Blog'`
2. Load the printed URL in the lab browser and click the "Back to Blog" link (the payload breaks out of the `fetch` body string in the `javascript:` URL and fires `alert` via `onerror`, since `()`, `[]` and backticks are stripped).
