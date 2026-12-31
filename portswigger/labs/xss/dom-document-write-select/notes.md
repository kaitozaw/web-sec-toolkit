# DOM XSS in document.write sink using source location.search inside a select element

https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink-inside-select-element

## Exploit

1. `python -m lib.xss.fire <lab-url> --path /product --param storeId --base productId=1`
2. Load the printed URL in the lab browser.
