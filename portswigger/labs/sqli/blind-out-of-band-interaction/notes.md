# Blind SQL injection with out-of-band interaction

https://portswigger.net/web-security/sql-injection/blind/lab-out-of-band

## Exploit

1. `python portswigger/labs/sqli/blind-out-of-band-interaction/solve.py <lab-url> <collaborator-domain>` (needs Burp Pro; lab firewall allows only Burp Collaborator)
2. Poll Collaborator; a DNS interaction solves the lab.
