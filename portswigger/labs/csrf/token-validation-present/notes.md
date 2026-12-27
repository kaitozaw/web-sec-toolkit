# CSRF where token validation depends on token being present

https://portswigger.net/web-security/csrf/bypassing-token-validation/lab-token-validation-depends-on-token-being-present

## Exploit

1. `python -m lib.csrf.form <lab-url> <exploit-url>`
2. The exploit is delivered to the victim; the lab is solved.
