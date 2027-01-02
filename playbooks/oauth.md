# OAuth 2.0 Authentication

Recon the provider's config first: `/.well-known/oauth-authorization-server`, `/.well-known/openid-configuration`.

## Grant flows

Browser in the middle mediates client ↔ OAuth service (redirect). The back channel is client ↔ OAuth service (direct).

### Authorization code grant (code via browser, token via back channel)

```
   Client app                 User's browser                OAuth service
       │                           │                                     │
       │ 1. redirect to /auth ───▶ │ ── GET /auth?… ───────────────────▶ │
       │   client_id, redirect_uri,│                                     │
       │   scope, state,           │                                     │
       │   response_type=code      │                                     │
       │                           │ 2. ◀────── log in + consent ──────▶ │
       │                           │                                     │
       │ ◀─ 3. /callback?code ──── │ ◀── 302 redirect_uri?code=&state= ─ │
       │                           │                                     │
       │ 4. POST /token  code+client_id+client_secret+redirect_uri ────▶ │  ┐ back
       │ ◀─ 5. { access_token } ───────────────────────────────────────  │  │ channel
       │                           │                                     │  │ (no
       │ 6. GET /userinfo  Bearer <token> ─────────────────────────────▶ │  │ browser)
       │ ◀─ 7. { username, email } ───────────────────────────────────── │  ┘
       │                           │                                     │
       │ 8. ─▶ User logged in      │                                     │
```

### Implicit grant (token straight to the browser, no back channel)

```
   Client app                 User's browser                OAuth service
       │                           │                                     │
       │ 1. redirect to /auth ───▶ │ ── GET /auth?… ───────────────────▶ │
       │   client_id, redirect_uri,│                                     │
       │   scope, state,           │                                     │
       │   response_type=token     │                                     │
       │                           │ 2. ◀────── log in + consent ──────▶ │
       │                           │                                     │
       │                           │ ◀─ 3. 302 redirect_uri#access_token │  (token in fragment)
       │                           │                                     │
       │                           │ 4. ─ GET /userinfo  Bearer <token> ▶│
       │                           │ ◀─ 5. { username, email } ───────── │
       │                           │                                     │
       │ ◀─ 6. POST /authenticate  │ (JS submits email + token →         │
       │      { email, token }     │  client creates the session)        │
       │                           │                                     │
       │ 7. ─▶ User logged in      │                                     │
```

## Exploits

- **Improper implementation of the implicit grant**: `POST /authenticate` trusts the email/id in the body — swap it to the victim's, keep your own token.
- **Flawed CSRF protection**: no/unchecked `state` — get the victim to load your captured callback so their account binds to your login (account takeover).
- **Leaking authorization codes and access tokens**: weak `redirect_uri` check — point it at your exploit server to steal the code/token.
- **Flawed scope validation**: scope not re-checked — add an extra `scope` on `POST /token` (code) or on `/userinfo` (implicit) for unapproved privileges.
- **Unverified user registration**: provider doesn't verify email — register the victim's email there, the client logs you in as them.
- **OpenID Connect**: `request_uri` by reference → SSRF + `redirect_uri` bypass; or unauthenticated dynamic client registration (`/openid/register`) → SSRF via attacker URIs.
