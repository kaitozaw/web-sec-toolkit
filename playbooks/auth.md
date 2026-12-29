# Authentication

Capture the login flow in Proxy history → **Repeater** / **Intruder**. Branch on the weak part.

```
login form           → (1) password-based
second factor        → (2) MFA
cookie/reset/change  → (3) other mechanisms
```

## (1) password-based

Find a valid username (distinguisher), then brute-force its password.

Enumerate usernames — submit candidates, spot the valid one by:

| signal | how to read it |
|---|---|
| error text | valid vs invalid differ, even by one char / trailing space |
| status code | valid vs invalid differ |
| response time | valid user + huge password hashes slower |
| lockout message | valid user triggers it after N tries; invalid never does |

Brute-force / bypass — each is one Intruder attack:

| defence | bypass | attack type |
|---|---|---|
| none | password list vs one user | Sniper |
| per-account lockout | **spray**: few common pw × many users | Cluster bomb |
| per-account lockout | **stuffing**: leaked user:pass pairs, 1 try each | Pitchfork |
| counter reset on success | insert your own valid login between guesses | Sniper |
| per-IP limit | spoof `X-Forwarded-For` per request | Sniper |

## (2) MFA

Reach the code step as your own account, then:

- **Skip** — after the password step, request a logged-in-only page directly. Loads → code unenforced.
- **Logic** — step 2 identifies the account from a cookie/param set in step 1; change it to the victim.
- **Brute** — short numeric code with no limit → Intruder over all values. Session drops per try? re-establish the login first via a **macro** (or Turbo Intruder).

## (3) other mechanisms

| Target | attack |
|---|---|
| remember-me cookie | decode (Inspector); static formula / unsalted hash → forge victim's, or crack offline |
| reset — param | request carries the account to reset → point it at the victim |
| reset — token | request your own reset, drop/blank the token on submit → resets without it |
| reset — poisoning | reset URL built from a request header → point it at your server, read victim's token |
| change password | reuses login's checks → enumerate / brute via the change form |
