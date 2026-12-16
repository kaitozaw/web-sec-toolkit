# DOM-based

## Recon: find sources & sinks first

```
python -m lib.dom.scan <lab-url>
```

Fetches the page + its external `.js`, lists every source/sink hit with `file:line`.
Pair a listed source (attacker input) with a listed sink (dangerous op), then exploit per sink.

Sources to look for: `location.*` / `document.URL` / `document.referrer` / `document.baseURI`,
`window.name`, `addEventListener('message')` (`e.data`), `document.cookie`,
`localStorage`/`sessionStorage`, `history.state`.

## Sink → exploit (PortSwigger order)

| Vulnerability | Example sink | Exploit | Solver |
|---|---|---|---|
| DOM XSS | `document.write()` | `<img src=1 onerror=...>`; `document.write` can break out of the current tag | — |
| Open redirection | `window.location` | external redirect; `javascript:` for same-doc XSS | ✓ `redirect.py` |
| Cookie manipulation | `document.cookie` | write a cookie that triggers XSS on another page | ✓ `driver (cookie)` |
| JavaScript injection | `eval()` | inject a JS expression → arbitrary exec (also `Function`, `setTimeout(str)`) | — |
| Document-domain manipulation | `document.domain` | relax SOP to a parent domain | — |
| WebSocket-URL poisoning | `WebSocket()` | control the WS URL → attacker endpoint | — |
| Link manipulation | `element.src` | `.src`/`.href`/`setAttribute` → `javascript:` (href) or attacker URL | — |
| Web message manipulation | `postMessage()` | `addEventListener('message')` feeds `e.data` to a sink → send a crafted message | ✓ `driver (web-msg-*)` |
| Ajax request-header manipulation | `setRequestHeader()` | inject a header value into the AJAX request | — |
| Local file-path manipulation | `FileReader.readAsText()` | control the file/path being read | — |
| Client-side SQL injection | `ExecuteSql()` | inject into the WebSQL query | — |
| HTML5-storage manipulation | `sessionStorage.setItem()` | poison stored data later read back as a source | — |
| Client-side XPath injection | `document.evaluate()` | inject into the XPath expression | — |
| Client-side JSON injection | `JSON.parse()` | inject JSON that changes the parsed structure | — |
| DOM-data manipulation | `element.setAttribute()` | control an attribute (`href`/`src` → injection) | — |
| Denial of service | `RegExp()` | catastrophic-backtracking regex (ReDoS) | — |

Unchecked rows: exploit by hand from the one-liner. Checked rows: run the solver below.

## Running the solver (checked rows)

### Open redirection — `redirect.py`

```
python portswigger/labs/dom/open-redirection/solve.py <lab-url> <exploit-url>
```

### Cookie manipulation — `driver (cookie)`

```
python portswigger/labs/dom/cookie-manipulation/solve.py <lab-url> <exploit-url>
```

### Web message manipulation — `driver (web-msg-*)`

```
python portswigger/labs/dom/web-messages/solve.py           <lab-url> <exploit-url>   # innerHTML sink
python portswigger/labs/dom/web-messages-js-url/solve.py     <lab-url> <exploit-url>   # location.href + indexOf('http:')
python portswigger/labs/dom/web-messages-json-parse/solve.py <lab-url> <exploit-url>   # JSON.parse → iframe.src
```

### Also in the driver — DOM clobbering (separate topic)

```
python portswigger/labs/dom/dom-clobbering/solve.py            <lab-url>                 # clobber-anchor
python portswigger/labs/dom/dom-clobbering-attributes/solve.py <lab-url> <exploit-url> --path '/post?postId=N'  # clobber-form
```