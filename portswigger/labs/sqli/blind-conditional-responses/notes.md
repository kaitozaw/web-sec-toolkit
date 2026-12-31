# Blind SQL injection with conditional responses

https://portswigger.net/web-security/sql-injection/blind/lab-conditional-responses

## Exploit

1. python -m lib.sqli.blind_bool <lab-url> --path / --cookie TrackingId --probe plain --true-match "Welcome back"
2. Log in as administrator with the recovered password to solve the lab.
