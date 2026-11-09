# Blind SQL injection with out-of-band data exfiltration

https://portswigger.net/web-security/sql-injection/blind/lab-out-of-band-data-exfiltration

The query runs asynchronously and the lab firewall only allows Burp
Collaborator's default public server, so this lab needs Burp Suite Professional
(interactsh / other OAST servers are blocked). The admin password is leaked as a
subdomain of the Collaborator domain in the DNS lookup.

## Exploit

1. In Burp (Pro), generate a Collaborator payload domain.
2. `python portswigger/labs/sqli/blind-out-of-band-data-exfiltration/solve.py <lab-url> <collaborator-domain>`
3. Read the password from the DNS interaction (`<PASSWORD>.<collaborator-domain>`),
   then log in as `administrator` to solve the lab.
