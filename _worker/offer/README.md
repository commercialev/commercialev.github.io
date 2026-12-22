# Offer form Worker

A Cloudflare Worker that receives the offer form on `/domain-for-sale/` and
emails each offer to the owner. GitHub Pages doesn't publish this folder.

It runs only on `commercialevs.co.uk/api/offer`; everything else on the site
still comes from GitHub Pages. For each offer it:

1. accepts only a `POST` of JSON (up to 16 KB) from `https://commercialevs.co.uk`
2. limits each IP address to 5 offers a minute
3. drops anything that fills the hidden `website` field (bots), while still answering "sent"
4. checks the name, email address and offer amount
5. checks the Cloudflare Turnstile token with Cloudflare (`action` must be `offer`, hostname must be `commercialevs.co.uk`)
6. emails the offer through Cloudflare Email Routing, with the buyer as `Reply-To`

Nothing is stored. Each request writes one line to Workers Logs with its
outcome only (for example `sent`, `invalid field`, or `robot check failed`
with Turnstile's error codes), never names, email addresses, amounts or
messages. Read them in the dashboard under Workers & Pages →
commercialevs-offer → Logs.

## Set it up (once)

You need the Cloudflare account that runs `commercialevs.co.uk`, and Node.js 20
or later.

1. **Email Routing.** In the Cloudflare dashboard, open `commercialevs.co.uk`
   → Email → Email Routing. Turn it on and let it add its DNS records. Under
   Destination addresses, add the inbox that should receive offers and click
   the link in the email Cloudflare sends.
2. **Turnstile.** In the dashboard, open Turnstile → Add widget. Name it
   "Offer form", add the hostname `commercialevs.co.uk`, and choose Managed.
   Copy the **site key** (public) and the **secret key** (private).
3. **Deploy the Worker.** From this folder:

   ```sh
   npm install
   npx wrangler login
   npx wrangler deploy
   npx wrangler secret put TURNSTILE_SECRET   # paste the Turnstile secret key
   npx wrangler secret put OFFER_TO           # type the verified inbox address
   ```

4. **Turn the form on.** Put the Turnstile site key in `data-sitekey=""` on
   the `<form id="offer-form">` in `domain-for-sale/index.html`, commit and
   push. Until then the page shows the Google Form button instead.
5. **Test it.** Open https://commercialevs.co.uk/domain-for-sale/, send a
   test offer, and check that the email arrives and that Reply goes to the
   address you entered.

Never commit the secret key or the inbox address. They live only in the
Worker's secrets.

## Settings

| Name | Where | What |
|---|---|---|
| `TURNSTILE_SECRET` | secret | Turnstile secret key |
| `OFFER_TO` | secret | Inbox for offers; must be a verified Email Routing destination |
| `OFFER_FROM` | `wrangler.toml` | Sender address on `commercialevs.co.uk` |
| `ALLOWED_ORIGINS` | `wrangler.toml` | Pages allowed to post offers, comma-separated |
| `ALLOWED_HOSTNAMES` | `wrangler.toml` | Hostnames Turnstile tokens must come from, comma-separated |
| `MAILER` | `wrangler.toml` | Email Routing binding |
| `OFFER_LIMITER` | `wrangler.toml` | Rate limit: 5 a minute per IP address |

If the form is ever served from another hostname, add it to both
`ALLOWED_ORIGINS` (with `https://`) and `ALLOWED_HOSTNAMES`, and to the
Turnstile widget's hostnames.

## Develop

```sh
npm test                 # unit tests (no Cloudflare account needed)
npm run check            # wrangler deploy --dry-run: checks the config builds
```

`src/handler.js` holds all the logic and takes its dependencies as arguments,
so the tests run in plain Node. `src/index.js` only wires it to Cloudflare.

## Responses

The form script (`/js/offer.js`) reads these:

| Status | Body | When |
|---|---|---|
| 200 | `{"ok":true}` | Offer sent (or a bot was quietly dropped) |
| 400 | `{"ok":false,"error":"…","field":"…"}` | A field is missing or invalid, or the robot check failed (`field` is `token`) |
| 403 / 405 / 413 / 415 | `{"ok":false,"error":"…"}` | Wrong site, method, size or content type |
| 429 | `{"ok":false,"error":"…"}` | Too many offers from one IP address |
| 502 | `{"ok":false,"error":"…"}` | The email couldn't be sent |
