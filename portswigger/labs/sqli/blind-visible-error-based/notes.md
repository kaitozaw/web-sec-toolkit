# Visible error-based SQL injection

https://portswigger.net/web-security/sql-injection/blind/lab-sql-injection-visible-error-based

## Exploit

1. python -m lib.sqli.error <lab-url> --path / --cookie TrackingId
2. Log in as administrator with the recovered password to solve the lab.
