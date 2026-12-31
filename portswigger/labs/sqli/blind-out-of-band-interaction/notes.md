# Blind SQL injection with out-of-band interaction

https://portswigger.net/web-security/sql-injection/blind/lab-out-of-band

## Exploit

1. python -m lib.sqli.oob <lab-url> <collaborator-domain> --path / --cookie TrackingId (needs Burp Pro; lab firewall allows only Burp Collaborator)
2. Poll Collaborator; a DNS interaction solves the lab.
