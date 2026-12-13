# SameSite Strict bypass via client-side redirect

https://portswigger.net/web-security/csrf/bypassing-samesite-restrictions/lab-samesite-strict-bypass-via-client-side-redirect

## Exploit

1. `python portswigger/labs/csrf/samesite-strict-client-redirect/solve.py <lab-url> <exploit-url>`
2. The script delivers the exploit to the victim; the lab is solved after the redirect fires.
