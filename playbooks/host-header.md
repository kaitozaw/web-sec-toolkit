# HTTP Host Header Attacks

Burp keeps the Host header separate from the target IP, so edit it freely in Repeater and
the request still reaches the lab.

## Non-blind — the app uses the Host value internally

Probe: tamper the Host and read the response. If rejected (`Invalid Host header`), defeat
the validation, then identify where the injected Host surfaces.

```
GET / HTTP/1.1
Host: evil.example
```

Flawed validation:
```
port:      Host: lab.net:evil
suffix:    Host: notlab.net   |   Host: evil.lab.net
duplicate: two Host: lines (components disagree on which wins)
absolute:  GET https://lab.net/ HTTP/1.1  +  Host: evil
wrapping:  Host: evil  then a space-indented  " Host: lab.net"
override:  keep real Host, add  X-Forwarded-Host: evil
           (also X-Host, X-Forwarded-Server, X-HTTP-Host-Override, Forwarded;
            Param Miner → Guess headers to find which are supported)
```

Branch on where the Host value lands:
- **Password reset poisoning** — reset link built from Host → point it at your exploit server to steal the token.
- **Web cache poisoning** — Host reflected into a cached response → stored XSS. See `web-cache-poisoning.md`.
- **Classic server-side** — Host reaches a query/template/log → SQLi/SSTI probes (blind OOB → `sqli.md`).
- **Bypassing authentication** — page trusts the Host → set it to the internal name.

Fallback, if the Host lands nowhere exploitable but a hidden vhost is plausible:
- **Virtual host brute-forcing** — leaked name → request it directly; unknown → Intruder the Host with a subdomain wordlist, hit stands out by status/length.

## Blind — an intermediary routes on the Host value

Probe: put a Burp Collaborator domain in the Host, then poll Collaborator. A DNS/HTTP hit
= the intermediary resolves and routes arbitrary Host values → SSRF proxy.

- **Routing-based SSRF** — set Host to an internal IP (leaked, or Intruder-sweep `192.168.0.0/16`) to hit internal systems like `/admin`.

## Cross-cutting — connection state attacks

A server that validates only the first request per connection: send an innocent first
request, then the malicious Host on the same connection (Repeater → send group in sequence,
single connection) to slip past any gate above.
