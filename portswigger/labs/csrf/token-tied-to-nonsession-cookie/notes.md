# CSRF where token is tied to non-session cookie

https://portswigger.net/web-security/csrf/bypassing-token-validation/lab-token-tied-to-non-session-cookie

## Exploit

1. Log in, read a valid `csrf` token and its matching `csrfKey` cookie from your own session (Burp), then `python -m lib.csrf.form <lab-url> <exploit-url> --token-value <valid-token> --inject-name csrfKey --inject-value <valid-csrfKey>`
2. The exploit is delivered to the victim; the lab is solved.
