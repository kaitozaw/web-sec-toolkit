# CSRF where Referer validation depends on header being present

https://portswigger.net/web-security/csrf/bypassing-referer-based-defenses/lab-referer-validation-depends-on-header-being-present

## Exploit

1. `python -m lib.csrf.form <lab-url> <exploit-url> --referrer no-referrer`
2. The exploit is delivered to the victim; the lab is solved.
