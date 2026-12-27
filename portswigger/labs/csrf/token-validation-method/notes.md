# CSRF where token validation depends on request method

https://portswigger.net/web-security/csrf/bypassing-token-validation/lab-token-validation-depends-on-request-method

## Exploit

1. `python -m lib.csrf.form <lab-url> <exploit-url> --method GET`
2. The exploit is delivered to the victim; the lab is solved.
