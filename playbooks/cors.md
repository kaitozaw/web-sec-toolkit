# CORS

```
python -m lib.cors.driver <lab-url> <exploit-url> --vector <name>
```
Publishes an exploit that makes the victim's browser read a credentialed endpoint
(`--target-path`, default `/accountDetails`) cross-origin and post the response to the
exploit server (`--sink`, default the exploit server's `/log`). Delivers on run; then read
the exploit server **Access log** and submit the captured `apikey`. `--no-deliver` only stores.

## Pick `--vector` — resend `/accountDetails` in Burp Repeater with a spoofed `Origin:`

| Observation                                                   | Vector    | solve.py / flags |
|---------------------------------------------------------------|-----------|------------------|
| any `Origin:` reflected in `Access-Control-Allow-Origin`      | `reflect` | `reflected-origin` (`--sink /log`, relative) |
| only `Origin: null` reflected                                 | `null`    | `null-origin` (sandboxed iframe → null origin) |
| `http://` subdomain reflected; subdomain has an XSS sink      | —         | `insecure-subdomain` (bespoke `--payload`) |

`--vector reflect` serves a bare `<script>`; `--vector null` wraps it in a
`sandbox="allow-scripts allow-top-navigation allow-forms"` iframe `srcdoc`.

## Insecure protocols (subdomain XSS)

Not a generic vector — the `stock` subdomain sends `X-Frame-Options: SAMEORIGIN` and Chrome
upgrades its `http://` page, so the exploit lives in the lab's `solve.py`: it injects the
exfil XHR into the stock checker's `productId` XSS, opens it with `window.open`, then after a
delay navigates the popup to `/exploit?race` which runs `history.back()` to make Chrome load
the page over HTTP. Adjust the `window.open`/delay/`history.back()` race there if it stalls.
`--payload '<html>'` ships any fully custom body.
