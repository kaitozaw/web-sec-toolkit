# SameSite Strict bypass via client-side redirect

https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions/lab-samesite-strict-bypass-via-client-side-redirect

## Exploit

1. `python -m lib.csrf.client_redirect <lab-url> <exploit-url>`
2. The exploit is delivered to the victim; the lab is solved after the redirect fires.
