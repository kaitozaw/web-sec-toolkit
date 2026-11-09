# Blind SQL injection with out-of-band interaction

https://portswigger.net/web-security/sql-injection/blind/lab-out-of-band

The query runs asynchronously (no in-band signal) and the lab firewall only
allows Burp Collaborator's default public server — interactsh / other OAST
servers are blocked, so this lab needs Burp Suite Professional.

## Exploit

1. In Burp (Pro), generate a Collaborator payload domain.
2. `python portswigger/labs/sqli/blind-out-of-band-interaction/solve.py <lab-url> <collaborator-domain>`
   (or paste the same Oracle `EXTRACTVALUE` payload into the TrackingId cookie
   in Repeater and "Insert Collaborator payload").
3. Poll Collaborator; a DNS interaction solves the lab.
