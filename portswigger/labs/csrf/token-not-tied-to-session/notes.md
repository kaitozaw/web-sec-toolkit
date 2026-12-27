# CSRF where token is not tied to user session

https://portswigger.net/web-security/csrf/bypassing-token-validation/lab-token-not-tied-to-user-session

## Exploit

1. Log in, read a valid CSRF token from your own `/my-account` (Burp), then `python -m lib.csrf.form <lab-url> <exploit-url> --token-value <valid-token>`
2. The exploit is delivered to the victim; the lab is solved.
