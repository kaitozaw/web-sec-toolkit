# Business logic vulnerabilities

- **Excessive trust in client-side controls**: the server trusts values validated only in the browser; change them in Burp (e.g. `price=1`).
- **Failing to handle unconventional input**: negative, huge, overlong or wrong-type values break the logic (e.g. `quantity=-1`, integer overflow, truncated email).
- **Making flawed assumptions about user behavior**: remove parameters one at a time (name and value), skip, repeat or reorder steps, and retry restricted actions after passing the initial checks (e.g. change email after registration).
- **Domain-specific flaws**: discounts and price adjustments aren't rechecked when the state changes (e.g. remove items after the discount applies, alternate coupons).
- **Providing an encryption oracle**: the app encrypts your input and returns the ciphertext; reuse it where the same key is trusted (e.g. forge a `stay-logged-in` cookie).
- **Email address parser discrepancies**: the validator and the mailer parse one address as different domains; use encoded addresses to pass a domain allowlist (e.g. `=?utf-7?q?attacker&AEA-<exploit-host>&ACA-?=@<allowed-domain>`).
