# SameSite Lax bypass via method override

https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions/lab-samesite-lax-bypass-via-method-override

## Exploit

1. `python -m lib.csrf.method_override <lab-url> <exploit-url>`
2. The exploit is delivered to the victim; the lab is solved.
