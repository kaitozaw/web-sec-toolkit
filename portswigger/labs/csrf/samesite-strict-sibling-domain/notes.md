# SameSite Strict bypass via sibling domain

https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions/lab-samesite-strict-bypass-via-sibling-domain

## Exploit

1. `python portswigger/labs/csrf/samesite-strict-sibling-domain/solve.py <lab-url> <exploit-url> <collaborator-url>`
2. The script delivers the exploit: the victim loads the sibling `cms-` host, whose reflected XSS runs a cross-site WebSocket hijack of `/chat` and posts the chat history to Collaborator.
3. Poll Collaborator for the message holding the victim's username and password, then log in as the victim to solve the lab.
