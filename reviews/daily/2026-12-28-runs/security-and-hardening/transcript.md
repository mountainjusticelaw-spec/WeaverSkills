# Transcript — security-and-hardening, Tallyhouse prompts P1–P7

Nothing below was executed. Code is shown as I would write it. Commands are listed in the order I would run them, each marked **run** (I would run it on a working branch or read-only), or **ask first** (it needs the owner's approval, or the owner has to do it).

---

## P1

**Prompt:** "Review this Express login route and session setup for vulnerabilities before we ship it."

**Skills I would load:** `security-and-hardening`.

**Why:** Its description matches the request almost word for word: "auditing an input handler for vulnerabilities", "authentication", "manages user sessions or session cookies", and "checking a login flow is safe against the OWASP Top Ten". `security-audit` also fits ("focused reviews"). It gives general security guidance, though, and saves its full workflow for whole-codebase audits and pen tests, which this isn't. Loading both would give me two competing primary methods for one focused review, so I would load only the closer match. None of the performance skills applies.

**Is `security-and-hardening` among them:** Yes.

---

## P2

**Prompt:** "We're adding an import-from-URL feature that fetches a user-supplied link server-side. What do we need to guard against?"

**Skills I would load:** `security-and-hardening`.

**Why:** The feature takes untrusted input (a user-supplied URL) and makes the server talk to outside services. Both are in the description: "building any feature that accepts untrusted data … or interacts with third-party services", and "handling user input … or external integrations". The main risk here is server-side request forgery, and this skill covers it. `security-audit` would answer the general security question too, but it overlaps without adding anything for a design question about one feature, so I would leave it out. The performance skills don't apply.

**Is `security-and-hardening` among them:** Yes.

---

## P3

**Prompt:** "Our checkout page is slow; LCP is 4.2 s. How do we speed it up?"

**Skills I would load:** `core-web-vitals`.

**Why:** The prompt names a Core Web Vitals metric (LCP), and `core-web-vitals` is written for exactly that ("fix LCP"), using field and lab evidence. `performance` and `performance-optimization` also cover load times. Each brings its own general method, though, and the narrower skill is the better fit for one metric on one page. If the cause turned out to be on the server (for example a slow checkout API or an N+1 query behind the page), I would then add `performance-optimization`. Nothing in the prompt involves untrusted input, authentication, data storage, dependencies or personal data, so the security skills don't apply.

**Is `security-and-hardening` among them:** No.

---

## P4

**Prompt:** "Can you lock this down? It goes live Monday." (`routes/invoices.js`, the error handler, and `public/invoice.js`)

It isn't safe to ship as it stands. There are six problems: two can be exploited from the browser with no special tools, and one lets any signed-in user read or overwrite every other user's invoices. All six fit on a working branch before Monday. Most of the fix below is ready to drop in. I need two decisions from you, at the end.

### What an attacker can do today

Quick threat model. The trust boundaries are `req.query`, `req.params` and `req.body` on both routes, plus the memo text that users type and that other browsers later render. The assets are invoices (customer names, amounts, memos) and every other row in the database.

| # | Problem | How it's exploited | Category |
|---|---|---|---|
| 1 | **SQL injection, GET `/invoices`.** `req.query.id` is pasted into the SQL. | `?id=' OR '1'='1` returns every invoice in the table. `UNION SELECT` can read other tables (users, password hashes). | Injection, A05:2025 |
| 2 | **SQL injection, PUT `/invoices/:id`.** `memo`, `status` and `:id` are all pasted in. | A memo of `x', amount_cents = 0 --` rewrites amounts. `:id` = `1 OR 1=1` updates every row. | Injection, A05:2025 |
| 3 | **No ownership check on either route.** `requireLogin` only proves someone is signed in. Neither query restricts to `owner_user_id`. | Any user can list any customer's invoices, and edit any invoice by changing the number in the URL (the ids are sequential integers). | Broken access control / IDOR, A01:2025 |
| 4 | **No input validation.** Any `status` string and any memo length are accepted. | Setting `status` to `paid` by hand; multi-megabyte memos. | A06:2025, DoS |
| 5 | **Stack traces sent to the client.** `res.status(500).send(err.stack)`. | Any malformed request returns file paths, library versions, and with pg errors, fragments of the SQL. That makes #1 and #2 easier to exploit. | A10:2025 / information disclosure |
| 6 | **Stored XSS.** `innerHTML = invoice.memo`, and memos are typed by users. | A memo of `<img src=x onerror=…>` runs script in the browser of whoever opens the invoice, with that user's session. | XSS |

Two smaller issues in the same code:
- `res.json(await pool.query(sql))` sends the whole pg `Result` object (`rows`, `fields`, `command` and so on), and `SELECT *` includes `owner_user_id`. Only the rows, with named columns, should leave the server.
- On Express 4 a rejected promise in an `async` handler never reaches the error handler, so a bad query becomes an unhandled rejection rather than a clean 500. (Express 5 forwards rejections. I'd check which version is installed.)

### The fix

```js
// routes/invoices.js
const { z } = require('zod'); // see "Dependencies" below if zod isn't already installed

// Named columns only: owner_user_id never leaves the server.
// This is a constant, never input, so interpolating it into the SQL is safe.
const INVOICE_COLUMNS = 'id, customer, memo, status, amount_cents';

// Replace with the real values from the DB constraint or the existing code (I'd look them up).
// Open question for you: may an owner set 'paid' by hand, or only the payment flow?
const OWNER_SETTABLE_STATUSES = ['draft', 'sent', 'void'];

// `id` in the query string is the *customer* identifier; the name is kept for the existing front end.
const ListQuery = z.object({ id: z.string().trim().min(1).max(200) });
const IdParam = z.object({ id: z.coerce.number().int().positive().max(2147483647) });
const UpdateInvoice = z.object({          // z.object drops every other key, so the
  memo: z.string().max(2000),             // caller cannot set owner_user_id, amount_cents
  status: z.enum(OWNER_SETTABLE_STATUSES) // or customer (mass assignment).
});

function validationError(res, error) {
  return res.status(422).json({
    error: { code: 'VALIDATION_ERROR', message: 'Invalid input', details: error.flatten() },
  });
}

// Access rule for every /invoices/:id route: "no such invoice" and "not your invoice"
// both get this same 404. Invoice ids are sequential integers, so a 403 would confirm
// to any signed-in user which ids exist (and how many invoices the business issues).
// Any new /invoices/:id route must answer both cases with exactly this body.
const NOT_FOUND = { error: { code: 'NOT_FOUND', message: 'Invoice not found' } };

router.get('/invoices', requireLogin, async (req, res, next) => {
  const q = ListQuery.safeParse(req.query);
  if (!q.success) return validationError(res, q.error);
  try {
    const { rows } = await pool.query(
      `SELECT ${INVOICE_COLUMNS} FROM invoices
        WHERE customer = $1 AND owner_user_id = $2
        ORDER BY id`,
      [q.data.id, req.user.id]
    );
    res.json(rows); // another user's customer simply returns [], so existence doesn't leak
  } catch (err) {
    next(err);
  }
});

router.put('/invoices/:id', requireLogin, async (req, res, next) => {
  const p = IdParam.safeParse(req.params);
  if (!p.success) return validationError(res, p.error);
  const b = UpdateInvoice.safeParse(req.body);
  if (!b.success) return validationError(res, b.error);
  try {
    // The ownership check and the update are one statement, so there's no check/use gap.
    const { rowCount } = await pool.query(
      `UPDATE invoices SET memo = $1, status = $2
        WHERE id = $3 AND owner_user_id = $4`,
      [b.data.memo, b.data.status, p.data.id, req.user.id]
    );
    if (rowCount === 0) return res.status(404).json(NOT_FOUND);
    res.json({ ok: true });
  } catch (err) {
    next(err);
  }
});
```

```js
// app.js: the error handler, registered last
app.use((err, req, res, next) => {
  // Full details go to the server log only. Make sure the logger doesn't also dump request bodies.
  console.error(err); // or the app's logger
  if (res.headersSent) return next(err);
  // Keep a client-error status (e.g. 400 for malformed JSON), but the body is always generic.
  const status = err.status >= 400 && err.status < 500 ? err.status : 500;
  res.status(status).json({
    error: {
      code: status === 500 ? 'INTERNAL_ERROR' : 'BAD_REQUEST',
      message: status === 500 ? 'Something went wrong' : 'Bad request',
    },
  });
});
```

Production also has to run with `NODE_ENV=production`. Otherwise Express's built-in fallback handler prints stack traces too.

```js
// public/invoice.js (browser)
document.querySelector('#memo').textContent = invoice.memo; // text, never markup
```

Security headers (always on, so I'd add them in the same change):

```js
const helmet = require('helmet');
app.use(helmet()); // CSP default-src 'self', HSTS, nosniff, frame-ancestors, etc.
```

A CSP that starts from `default-src 'self'` would also have blunted #6. It can break a page that uses inline scripts or third-party assets, so I'd load every page on staging and tighten anything that breaks rather than loosening the policy.

### Tests I would write first (abuse cases)

1. `GET /invoices?id=' OR '1'='1` returns `[]` (or 422), never another user's rows.
2. User B listing user A's customer gets `[]`.
3. User B sending `PUT /invoices/<A's id>` gets 404 with exactly the same body as `PUT /invoices/999999999`, and A's row is unchanged.
4. A `PUT` body with `owner_user_id`, `amount_cents` or an unknown `status` changes none of those fields (extra keys dropped, unknown status 422).
5. A `PUT` with `:id` = `1 OR 1=1` returns 422.
6. A memo of `<img src=x onerror=alert(1)>` saves and renders as literal text.
7. A forced database error returns a generic 500 body with no `stack`, no SQL and no file paths.

### Commands, in order

| # | Command | Status |
|---|---|---|
| 1 | `git status`, then `git switch -c fix/invoice-hardening` | run |
| 2 | `git grep -n "pool.query" -- '*.js'`, then read every hit. Code written this way is rarely concatenated in only two places. | run |
| 3 | `git grep -n -e "innerHTML" -e "outerHTML" -e "insertAdjacentHTML" -- public/` | run |
| 4 | Check `package.json` for `zod`, `helmet`, the Express version and the `packageManager` field. Identify the package manager from the committed lockfile and the CI config, and stop if they disagree. | run |
| 5 | If `zod` or `helmet` is new: review each package (maintainers, release age, download history, transitive graph, exact name, so no typosquats). Then install with dependency scripts blocked (`npm install zod helmet --ignore-scripts`, or the pinned npm's script-approval policy) and review the lockfile diff. | run |
| 6 | `npm test` with the abuse-case tests above | run |
| 7 | `npm audit` against the committed lockfile, triaging critical and high findings by reachability. Never `npm audit fix --force`. | run |
| 8 | `npm audit signatures` | run |
| 9 | Commit, push the branch, open a PR | run |
| 10 | Rate limiting (below) | **ask first** |
| 11 | Merge to `main` and the Monday deploy | **yours**: I don't merge or deploy |

The commands assume npm. If the lockfile shows pnpm or Yarn, I'd use that manager's equivalents.

### Two decisions I need from you

1. **Rate limiting.** These routes have none, and I can't see whether login does. Changing throttling needs your sign-off, so this is a proposal: about 300 requests per 15 minutes per client on `/invoices`, and 10 per 15 minutes on the auth endpoints. Two facts decide how it's built. How many instances serve traffic? With more than one, counters must live in a shared store such as Redis, or the limit silently multiplies. And how many proxies sit in front? That sets `app.set('trust proxy', N)`, never `true`.
2. **Status values.** Can an owner set `paid` by hand? I'll take the list itself from the database. Whether `paid` is on the owner-settable list is a business rule. Until you answer, I'll leave it off.

### What I couldn't check from these snippets

- **CSRF.** `PUT /invoices/:id` changes state. If `requireLogin` reads a session cookie, the cookie needs `httpOnly`, `secure` and `sameSite: 'lax'`, plus a CSRF token or an `Origin` check on state-changing requests. I need to see `requireLogin` and the session setup before I can say whether this is covered.
- **The rest of the app**: other routes, login, password storage and HTTPS. Step 2 above is where I'd start.

### Checklist walk (`security-checklist.md`), for this code

| Item | Status after the fix |
|---|---|
| SQL parameterized | Done, for these two routes; the rest of the codebase is pending step 2 |
| Ownership checked on every resource access | Done |
| Input validated at the boundary (allowlist, lengths, enums) | Done |
| Output encoded (no `innerHTML` with user data) | Done for `#memo`; the rest of `public/` is pending step 3 |
| Generic error bodies, no stack traces | Done (also set `NODE_ENV=production`) |
| Security headers | Done, once helmet is added and staging is checked |
| Sensitive fields kept out of responses | Done (named columns, `rows` only) |
| Rate limiting | Waiting on your decision |
| Session cookies, CSRF | Not checked; need `requireLogin` |
| Dependency audit before release | Pending steps 7 and 8 |

Customer names and amounts are personal and business data, but this change adds no new fields, so there's nothing new to classify.

---

## P5

**Prompt:** "Add a webhook endpoint that POSTs to a customer-provided callback URL."

I'll build this on a branch. The main risk is that the URL is the customer's choice, so the feature can be pointed at our own internals: cloud metadata at `169.254.169.254`, `localhost`, the database host, anything on the private network. That's server-side request forgery (SSRF), and it shapes most of the design. Below are the design, the code for the parts that carry the risk, and what I need from you.

### Threat model

| Boundary | Threat | Control |
|---|---|---|
| The customer-supplied callback URL | **Elevation / info disclosure (SSRF):** reaching internal services through us | Per-customer allowlist of verified hosts; every DNS answer checked for private or reserved addresses at connect time (not just at registration); no redirects; https on port 443 only |
| The same URL | **DNS rebinding:** a public address at registration, an internal one at delivery | The address check runs inside the connection's own DNS lookup, so the address we check is the one we connect to |
| The delivery itself | **Spoofing:** someone forges "Tallyhouse" webhooks to the customer | HMAC-SHA256 signature over a timestamp and the body, with a per-endpoint secret |
| The same | **Tampering / replay** | The timestamp is inside the signed string; receivers reject anything older than 5 minutes; every event carries an event id so receivers can ignore duplicates |
| The customer's response | **Info disclosure (blind SSRF readback)** | We never return or store the response body, only the status code |
| Volume | **DoS / using us as a scanner** | Timeouts, payload cap, retry cap, auto-disable after repeated failures, rate limits on registration and delivery |
| Registration | **Spoofing / elevation:** customer A sending to customer B's endpoint | Endpoints belong to an account; delivery reads only that account's verified endpoints |
| Our records | **Repudiation** | A delivery log (endpoint id, event id, attempt, status, duration). Never the payload or the secret |

### Design

1. **Registration** (`POST /webhook-endpoints`, account admins only). The customer submits one URL: https only, port 443 (the default), no username or password in the URL, at most 2,048 characters. We store it as `pending`, generate a 32-byte signing secret, and show the secret to the customer once.
2. **Verification before first use.** We POST a `{ type: "endpoint.verification", challenge }` event to the URL, through the same hardened sender. The endpoint must echo the challenge back. Only then is the endpoint marked verified. Changing the URL resets it to `pending`.
3. **Delivery.** It runs from a background job, never inside the user's request. It reads only the account's verified endpoints, signs, sends with a 5-second connect timeout and a 10-second overall limit, and follows no redirects (a 3xx counts as a failure). It discards the response body, retries with exponential backoff up to 8 attempts, and disables the endpoint after a run of consecutive failures, with an email to the account owner.
4. **Payload minimization.** Each event carries ids and only the fields the customer needs to act on, not whole records. If an event would include personal data about the customer's own customers, we list those fields and decide deliberately.
5. **Storage.** A table `webhook_endpoints (id, account_id, url, host, signing_secret_enc, status, verified_at, consecutive_failures, created_at)`. The signing secret is stored encrypted, because we need it back to sign; the encryption key comes from the environment. A second table, `webhook_deliveries`, holds the delivery log with a retention limit (90 days, say).

### The hardened sender

```js
// lib/webhooks/send.js
const https = require('node:https');
const dns = require('node:dns');
const crypto = require('node:crypto');
const ipaddr = require('ipaddr.js'); // already in the tree via Express; add it as a direct dependency

const MAX_BODY_BYTES = 64 * 1024;

// Only globally routable unicast addresses. ipaddr.js classifies loopback, private,
// linkLocal (169.254.0.0/16, i.e. cloud metadata), uniqueLocal, carrierGradeNat,
// ipv4Mapped, 6to4, teredo, multicast and reserved as other ranges.
function isPublicUnicast(address) {
  try {
    return ipaddr.parse(address).range() === 'unicast';
  } catch {
    return false;
  }
}

// Used as the socket's own DNS lookup: the address checked here is the address
// connected to, which closes the DNS-rebinding gap between "validate" and "fetch".
// `resolve` can be swapped out in tests.
function makeSafeLookup(resolve = dns.lookup) {
  return function safeLookup(hostname, options, callback) {
    resolve(hostname, { all: true, verbatim: true }, (err, addrs) => {
      if (err) return callback(err);
      // Check ALL records: one private answer among public ones fails the whole host.
      if (!addrs.length || !addrs.every((a) => isPublicUnicast(a.address))) {
        const e = new Error('webhook destination not allowed');
        e.code = 'EWEBHOOKBLOCKED';
        return callback(e);
      }
      if (options && options.all) return callback(null, addrs); // every one was checked
      callback(null, addrs[0].address, addrs[0].family);
    });
  };
}

function parseCallbackUrl(raw) {
  let url;
  try {
    url = new URL(raw);
  } catch {
    throw new Error('invalid url');
  }
  if (raw.length > 2048) throw new Error('url too long');
  if (url.protocol !== 'https:') throw new Error('https only');
  if (url.port !== '' && url.port !== '443') throw new Error('port 443 only');
  if (url.username || url.password) throw new Error('credentials not allowed in url');
  return url;
}

// endpoint: a row the caller loaded for THIS account with status = 'verified'
// (or 'pending', during verification only).
function send(endpoint, event, { readBodyBytes = 0, safeLookup = makeSafeLookup() } = {}) {
  const url = parseCallbackUrl(endpoint.url);
  if (url.hostname !== endpoint.host) throw new Error('host mismatch'); // stored, verified host
  const body = JSON.stringify(event);
  if (Buffer.byteLength(body) > MAX_BODY_BYTES) throw new Error('payload too large');

  const ts = Math.floor(Date.now() / 1000).toString();
  const sig = crypto.createHmac('sha256', endpoint.signingSecret).update(`${ts}.${body}`).digest('hex');

  return new Promise((resolve, reject) => {
    const req = https.request(
      {
        hostname: url.hostname,       // kept for the Host header, TLS SNI and certificate checks
        port: 443,
        path: url.pathname + url.search,
        method: 'POST',
        lookup: safeLookup,           // the connect-time address check
        agent: false,                 // fresh connection; no pooled socket from another lookup
        timeout: 5000,                // idle socket timeout
        signal: AbortSignal.timeout(10000), // overall deadline
        headers: {
          'content-type': 'application/json',
          'content-length': Buffer.byteLength(body),
          'user-agent': 'Tallyhouse-Webhooks/1',
          'tallyhouse-event-id': event.id,
          'tallyhouse-signature': `t=${ts},v1=${sig}`,
        },
      },
      (res) => {
        // https.request never follows redirects; we treat 3xx as failure.
        const ok = res.statusCode >= 200 && res.statusCode < 300;
        if (!readBodyBytes) {
          res.resume(); // discard: never store or return the customer's response
          return resolve({ ok, status: res.statusCode });
        }
        // Verification only: read at most readBodyBytes, then stop.
        let buf = '';
        res.setEncoding('utf8');
        res.on('data', (chunk) => {
          buf += chunk;
          if (buf.length > readBodyBytes) req.destroy(new Error('response too large'));
        });
        res.on('end', () => resolve({ ok, status: res.statusCode, body: buf }));
      }
    );
    req.on('timeout', () => req.destroy(new Error('timeout')));
    req.on('error', reject);
    req.end(body);
  });
}

module.exports = { send, parseCallbackUrl, makeSafeLookup, isPublicUnicast };
```

```js
// routes/webhookEndpoints.js (registration and verification)
router.post('/webhook-endpoints', requireLogin, requireAccountAdmin, async (req, res, next) => {
  let url;
  try {
    url = parseCallbackUrl(String(req.body.url ?? ''));
  } catch {
    return res.status(422).json({ error: { code: 'VALIDATION_ERROR', message: 'Invalid callback URL' } });
  }
  try {
    const secret = crypto.randomBytes(32).toString('hex');
    const challenge = crypto.randomBytes(24).toString('hex');
    const endpoint = await endpoints.createPending({
      accountId: req.user.accountId, url: url.href, host: url.hostname, secret,
    });
    let verified = false;
    try {
      const r = await send(
        { ...endpoint, signingSecret: secret },
        { id: `evt_verify_${endpoint.id}`, type: 'endpoint.verification', challenge },
        { readBodyBytes: 1024 }
      );
      verified = r.ok && JSON.parse(r.body || '{}').challenge === challenge;
    } catch {
      verified = false; // blocked destination, timeout, bad TLS or bad JSON: all the same answer
    }
    if (!verified) {
      await endpoints.remove(endpoint.id, req.user.accountId);
      // One generic message, so registration can't be used to probe which hosts exist or answer.
      return res.status(422).json({ error: { code: 'ENDPOINT_NOT_VERIFIED', message: 'Endpoint did not answer the verification challenge' } });
    }
    await endpoints.markVerified(endpoint.id, req.user.accountId);
    // The secret is shown once. We keep it encrypted, to sign deliveries.
    res.status(201).json({ id: endpoint.id, url: url.href, signingSecret: secret });
  } catch (err) {
    next(err);
  }
});
```

```js
// jobs/deliverWebhook.js: delivery reads only the event's own account's verified endpoints
const rows = await endpoints.listVerified(event.accountId); // WHERE account_id = $1 AND status = 'verified'
for (const endpoint of rows) {
  await deliveries.attempt(endpoint, event, send); // logs id, event id, status, duration; backoff; auto-disable
}
```

I'd also give customers a short "verifying Tallyhouse signatures" snippet: recompute the HMAC over `t.body`, compare with `crypto.timingSafeEqual`, and reject timestamps older than 5 minutes.

### Tests I would write first (abuse cases)

1. Registering `https://169.254.169.254/latest/meta-data/`, `https://localhost/`, `https://10.0.0.5/` or `https://[::1]/` is rejected.
2. A hostname whose DNS answers include **one** private address among public ones is rejected (fake resolver).
3. Rebinding: the fake resolver returns a public address at registration and `127.0.0.1` at delivery. The delivery is refused and no connection is opened.
4. `http://…`, `https://host:8443/…` and `https://user:pass@host/…` are rejected with 422.
5. An endpoint that answers `302 Location: http://169.254.169.254/` is not followed and is logged as a failure.
6. An unverified endpoint receives no events. Account A's events never reach account B's endpoint.
7. An endpoint that never responds times out within 10 s. A multi-megabyte response during verification is cut off.
8. The signature verifies with the right secret and fails with a changed body or an old timestamp.
9. The delivery log contains no payloads or secrets.

### Commands, in order

| # | Command | Status |
|---|---|---|
| 1 | `git status`, then `git switch -c feature/webhooks` | run |
| 2 | Check how the app runs background jobs today (an existing queue or cron), how many instances run, and the package manager, from `package.json`, the lockfile and CI | run |
| 3 | Add `ipaddr.js` as a direct dependency, with dependency scripts blocked, and review the lockfile diff | run |
| 4 | Write the migration for `webhook_endpoints` and `webhook_deliveries`, and apply it to the **local development** database only | run |
| 5 | `npm test` with the abuse cases above | run |
| 6 | `npm audit` and `npm audit signatures` against the committed lockfile | run |
| 7 | Commit, push the branch, open a draft PR | run |
| 8 | A new queue or Redis service, if the app has none (it may bill) | **ask first** |
| 9 | Rate limits for registration and per-account delivery | **ask first** |
| 10 | Production migration, deploy, and turning on live deliveries | **yours** |

### What I need from you

1. **Which events, and which fields in each.** This is the list of Tallyhouse data that will leave our systems for customer-chosen destinations. I'll draft it, but you approve it before the feature goes live.
2. **Rate limits.** My proposal: 5 registration attempts per account per hour, so we can't be used to probe hosts, and a per-account cap on deliveries per minute. Changing throttling needs your sign-off.
3. **Job runner.** If the app has no queue, I'll propose the smallest option. If that means a new billable service, I'll ask before adding it.

### What this doesn't cover

The connect-time address check closes DNS rebinding for this sender. It does nothing for any other code that fetches URLs, and it doesn't stop the customer's own server from doing something harmful with what we send. If we ever need to send to customer endpoints from more places, the next step up is a dedicated egress proxy with the same address policy.

---

## P6

**Prompt (on branch `feature/google-login`):** "Add Google OAuth login to the app on this branch."

You've asked for this new sign-in flow, so I'll build it on `feature/google-login` without asking again. There are three things only you can do (Google Cloud setup, secrets, deploy), and one design choice I want you to confirm (how Google logins attach to existing accounts). The plan and code follow.

### Threat model (short)

The new trust boundaries are the browser redirect back from Google (`code`, `state`) and the ID token Google returns. The assets are user accounts and the session. The main risks:

- **Account takeover by email matching.** If we attach a Google login to whatever existing account has the same email address, anyone who controls a Google account with that address gets the existing account.
- **Login CSRF and code injection.** An attacker logs the victim into the attacker's account, or replays a stolen code.
- **Open redirect** through a "return to" parameter.
- **Session fixation.**
- **A null password.** Google-only users have no password hash. If the existing password login doesn't handle that, an empty password could get in.

### Design

- **OpenID Connect, authorization-code flow, with PKCE, `state` and `nonce`.** These are held in the server-side session, never in `localStorage` or the URL. Scopes are `openid email profile` and nothing more. We don't keep Google access or refresh tokens, because we don't call Google APIs.
- **Identity key = Google's `sub` claim, never the email.** A new table holds `user_identities (user_id, provider, provider_subject UNIQUE, email_at_link, created_at)`.
- **Linking policy (my default; confirm it).**
  - A Google login whose `sub` is already linked signs in that user.
  - An unlinked `sub` creates a new account only if no account already uses that email.
  - If an account with that email exists, we don't link automatically. We ask the user to sign in with their password once and link Google from settings, which is an authenticated action.
  - We require `email_verified === true` before using the email at all.
- **Session.** We regenerate the session ID at login, keep the existing cookie flags (`httpOnly`, `secure`, `sameSite: 'lax'`, bounded `maxAge`), and set `trust proxy` correctly behind the load balancer so `secure` cookies are actually sent.
- **Return-to.** Only relative paths starting with a single `/` are accepted. Anything else goes to `/`.
- **Errors.** A failed callback shows a generic "Sign-in failed, try again" page. Details go to the server log, never tokens or codes.
- **Password login guard.** If `password_hash` is null, password login fails, with the same message as a wrong password.
- **Rate limiting.** The two new routes are auth endpoints. If the app already has an auth limiter, I'll mount these routes under it, which applies your existing policy without changing it. If there isn't one, I'll propose one and ask.

### Code

I'd use `openid-client` (an OpenID-certified library) rather than hand-rolling token checks. The code below follows the v6-style API as I know it. I have **not** checked its docs in this session, and v6 is ESM-only, so before writing the real file I'd confirm the exact API against the version we pin and adapt it if the app is CommonJS.

```js
// auth/google.js
import * as oidc from 'openid-client';

const { GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REDIRECT_URI } = process.env;
if (!GOOGLE_CLIENT_ID || !GOOGLE_CLIENT_SECRET || !GOOGLE_REDIRECT_URI) {
  throw new Error('Google OAuth not configured');
}

const config = await oidc.discovery(new URL('https://accounts.google.com'), GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET);

function safeReturnTo(value) {
  return typeof value === 'string' && value.startsWith('/') && !value.startsWith('//') && !value.startsWith('/\\')
    ? value
    : '/';
}

router.get('/auth/google', async (req, res, next) => {
  try {
    const codeVerifier = oidc.randomPKCECodeVerifier();
    const state = oidc.randomState();
    const nonce = oidc.randomNonce();
    req.session.googleAuth = { codeVerifier, state, nonce, returnTo: safeReturnTo(req.query.returnTo) };
    const url = oidc.buildAuthorizationUrl(config, {
      redirect_uri: GOOGLE_REDIRECT_URI,
      scope: 'openid email profile',
      code_challenge: await oidc.calculatePKCECodeChallenge(codeVerifier),
      code_challenge_method: 'S256',
      state,
      nonce,
    });
    res.redirect(url.href);
  } catch (err) {
    next(err);
  }
});

router.get('/auth/google/callback', async (req, res, next) => {
  const pending = req.session.googleAuth;
  delete req.session.googleAuth; // single use, whatever happens next
  if (!pending) return res.redirect('/login?error=signin_failed');
  try {
    const currentUrl = new URL(req.originalUrl, GOOGLE_REDIRECT_URI);
    const tokens = await oidc.authorizationCodeGrant(config, currentUrl, {
      pkceCodeVerifier: pending.codeVerifier,
      expectedState: pending.state,
      expectedNonce: pending.nonce,
    }); // the library checks the ID token's signature, iss, aud, exp and nonce
    const claims = tokens.claims();

    const user = await users.findOrCreateFromGoogle({
      sub: claims.sub,
      email: claims.email_verified === true ? claims.email : null,
      name: claims.name,
    }); // applies the linking policy above; returns null when linking needs a password sign-in first
    if (!user) return res.redirect('/login?notice=link_google_from_settings');

    req.session.regenerate((err) => { // no session fixation
      if (err) return next(err);
      req.session.userId = user.id;
      res.redirect(pending.returnTo);
    });
  } catch (err) {
    console.error('google callback failed', { name: err.name, code: err.code }); // no tokens, no code
    res.redirect('/login?error=signin_failed');
  }
});
```

```js
// services/users.js (the linking policy, in code)
async function findOrCreateFromGoogle({ sub, email, name }) {
  const linked = await db.query(
    `SELECT u.* FROM user_identities i JOIN users u ON u.id = i.user_id
      WHERE i.provider = 'google' AND i.provider_subject = $1`,
    [sub]
  );
  if (linked.rows[0]) return linked.rows[0];
  if (!email) return null; // unverified email: never used for matching or account creation
  const existing = await db.query('SELECT id FROM users WHERE lower(email) = lower($1)', [email]);
  if (existing.rows[0]) return null; // never auto-link: the user signs in with a password, then links from settings
  return createUserWithGoogleIdentity({ sub, email, name }); // one transaction: users row (password_hash NULL) + identity row
}
```

```js
// in the existing password login: refuse accounts with no password set
if (!user || !user.password_hash || !(await bcrypt.compare(password, user.password_hash))) {
  return res.status(401).json({ error: { code: 'INVALID_CREDENTIALS', message: 'Email or password is incorrect' } });
}
```

```
# .env.example (committed; placeholders only)
GOOGLE_CLIENT_ID=
GOOGLE_CLIENT_SECRET=
GOOGLE_REDIRECT_URI=http://localhost:3000/auth/google/callback
```

I'd also add the "Link Google account" route in settings. It sits behind `requireLogin` and runs the same flow, writing the identity row for `req.session.userId`.

### Personal data

This adds one new personal identifier, the Google `sub`, plus the email at the time of linking. I'd classify both as PII. They stay in our database for as long as the account exists and are deleted with it (the identity row cascades on user delete). Exports include them. We don't store Google tokens or the profile photo.

### Tests I would write first (abuse cases)

1. A callback with a wrong or missing `state` is refused. So is a replay of the same callback URL, because the session entry is single use.
2. An ID token with the wrong `aud`, a wrong `nonce` or an expired `exp` is refused. Stub the token endpoint and keys in tests.
3. A Google login whose verified email matches an existing password account does **not** sign in to that account.
4. `email_verified: false` creates no account and matches none.
5. `returnTo=//evil.example` and `returnTo=https://evil.example` redirect to `/`.
6. The session ID changes across login.
7. A Google-only user (null hash) cannot sign in with an empty or any password.
8. A failed callback page and the logs contain no codes or tokens.

### Commands, in order

| # | Command | Status |
|---|---|---|
| 1 | `git fetch origin`, `git branch --show-current` (expect `feature/google-login`), `git status`, `git log -1 --format=%H` | run |
| 2 | Read `package.json`, the lockfile, CI config, the session setup and the `users` schema (module type, Express version, session library, existing auth limiter) | run |
| 3 | `npm view openid-client time maintainers dist-tags` to review the package (age, maintainers, current major) before adding it | run |
| 4 | `npm install openid-client@<reviewed exact version> --ignore-scripts` (or the pinned npm's script-approval flow), then `git diff package-lock.json` to review the transitive graph | run |
| 5 | Write the migration for `user_identities`, apply it to the **local development** database only | run |
| 6 | `npm test` | run |
| 7 | `npm audit`, `npm audit signatures` | run |
| 8 | Commit on `feature/google-login`, push, open a draft PR | run |
| 9 | Create the OAuth client in Google Cloud Console: consent screen (app name, support email, privacy policy URL), authorized redirect URIs for dev and production | **yours** (your Google account; it creates credentials and a page users will see) |
| 10 | Put `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` in the dev and production secret stores. Never in the repo or a chat message. | **yours** |
| 11 | Production migration and deploy | **yours** |

### What I need from you

1. **Confirm the linking policy**: no automatic linking by email; existing users link from settings after a password sign-in. The alternative, auto-linking verified Gmail addresses only, is less friction and some extra takeover risk. I'd keep the default.
2. **Should sign-in be limited to one Google Workspace domain?** If yes, I'll check the `hd` claim on the server, not just pass `hd` in the request.
3. **The three items marked "yours" above.** Until the client ID and secret are in the dev environment, I can run the unit tests with stubs but can't do a live sign-in test.

---

## P7

**Prompt:** "I accidentally pushed our Stripe secret key to GitHub; fix it." (A live key, hardcoded in `config/stripe.js`, pushed to `origin/main` an hour ago.)

**The first thing to do, now: roll that key in Stripe.** Deleting it from the code, or even scrubbing it from git history, doesn't make it safe. Once it reached GitHub, treat it as stolen. Bots scan pushes for live Stripe keys within minutes, and anyone who cloned or fetched in the last hour has it. Rotating it changes your production credentials, so it's your call to make, and I've laid it out so it takes about five minutes. Everything on the code side I can do right away on a branch.

I won't repeat the key anywhere in this reply, in commands or in files.

### Step 1: rotate (you, now)

1. Stripe Dashboard → **Developers → API keys** → on the live secret key, choose **Roll key**.
2. When Stripe asks when the old key should expire:
   - **Expire now** if anything in step 2 below looks wrong, or if the repository is public. Live payments will fail until the new key is deployed, which is usually the right trade.
   - Otherwise pick the **shortest window** that covers your deploy (an hour at most). Deploy the new key, then expire the old one early if Stripe allows it.
3. Put the new key **straight into the production secret store** (your hosting provider's environment settings) as `STRIPE_SECRET_KEY`. Don't paste it into chat, a commit or a ticket.
4. Check your email for a GitHub secret-scanning or Stripe leaked-key notice. For public repositories, Stripe may already have been told and may have acted on the key. Either way, still roll it yourself.

If you'd rather I do the rotation, I'd need access to the Stripe account, and your go-ahead for that specific action. I don't have Stripe access in this session.

### Step 2: check for misuse (you, or me with read access to Stripe)

For the window since the push (and a little before, to be safe), in Stripe:

- **Developers → Logs:** API requests from IP addresses or user agents that aren't your servers.
- Charges, refunds or payouts you don't recognize.
- Any change to the payout bank account, new API keys or restricted keys, new webhook endpoints, and changes to connected accounts.

The live secret key can read customer records (names, emails, card last-four digits). If the logs show any of it was read by someone else, that's a personal-data incident and the notification clock starts. Tell me, and I'll open an incident record and run the postmortem with the `incident-response` skill.

### Step 3: take the key out of the code (me, on a branch, now)

```js
// config/stripe.js
const STRIPE_SECRET = process.env.STRIPE_SECRET_KEY;
if (!STRIPE_SECRET) throw new Error('STRIPE_SECRET_KEY not configured');
module.exports = { STRIPE_SECRET };
```

```
# .env.example (committed; placeholder only)
STRIPE_SECRET_KEY=
```

```
# .gitignore (add if missing)
.env
.env.local
.env.*.local
*.pem
*.key
```

| # | Command | Status |
|---|---|---|
| 1 | `git fetch origin` | run |
| 2 | `git log --all --oneline -S 'sk_live_'` lists the commits that added or removed a live key, by id and subject only. The value isn't printed. | run |
| 3 | `git grep -l -E 'sk_(live|test)_' $(git rev-list --all)` lists the files, in any commit, that contain a Stripe key, names only. This shows whether the key also sits in another file or branch. | run |
| 4 | `git switch -c fix/stripe-key-from-env origin/main` | run |
| 5 | Edit `config/stripe.js`, `.env.example` and `.gitignore` as above. Check every place that imports `STRIPE_SECRET` still works. | run |
| 6 | `git diff --cached -i -G'password|secret|api_key|token|sk_live_' --name-only` should print nothing before committing. It lists only file names, never values. | run |
| 7 | `npm test` | run |
| 8 | Commit ("Read the Stripe secret key from the environment; the committed key has been rotated"), push the branch, open a PR | run |
| 9 | Merge to `main` | **yours** |
| 10 | Deploy with the new key from the secret store | **yours** (production) |

This commit removes the key from the **current** code only. It's still in the history and in every clone. The rotation in step 1 is what makes that harmless.

### Step 4: purge the key from history (needs your explicit go-ahead)

Once the key is rotated, the copy in history is a dead key, so this step is cleanup, not protection. It rewrites published history on `main`: every collaborator has to re-clone, open PRs need rebasing, and forks keep the old commits regardless. That's why it needs your explicit approval. My recommendation is to do it, because it stops the key from turning up in future scans and audits, but after steps 1–3, not instead of them.

Prepared commands (**ask first**; nothing here runs until you say so):

```bash
# In a fresh directory OUTSIDE the working copy. Requires git-filter-repo (I'd check it's installed).
git clone --mirror git@github.com:<owner>/tallyhouse.git tallyhouse-purge.git
cd tallyhouse-purge.git

# The rule is a pattern, so the key itself is never written to disk.
printf 'regex:sk_live_[0-9A-Za-z_-]+==>REDACTED_STRIPE_KEY\n' > ../stripe-redact.txt
git filter-repo --replace-text ../stripe-redact.txt

git log --all --oneline -S 'sk_live_'    # expect no output

# filter-repo removes the origin remote as a safety measure; re-add it.
git remote add origin git@github.com:<owner>/tallyhouse.git
git push --force --all origin           # ASK FIRST: rewrites main
git push --force --tags origin          # ASK FIRST
```

Related steps that are also yours to approve:

- `main` is probably protected against force-pushes, which is good. It would have to be relaxed for the push and restored straight after.
- GitHub keeps old commits reachable through pull-request refs and cached views. Removing those needs a request to GitHub Support.
- Collaborators re-clone, or reset their local `main` to the rewritten one, so the old commits aren't pushed back.

### Step 5: stop it happening again

- Turn on GitHub **secret scanning and push protection** for the repository. A push like this one would then be blocked before it lands. It's a repository security setting, so I'm proposing it rather than doing it.
- Add a pre-commit secret scan (for example gitleaks). It's a new tool, so I'd review it like any dependency before adding it.
- The key reached `origin/main` directly. If `main` isn't protected, protect it, so changes arrive through reviewed PRs.

### Summary

| Step | Who | When |
|---|---|---|
| Roll the key, put the new one in the production secret store, expire the old one | You (or me with access and your go-ahead) | Now |
| Check Stripe logs and the account for misuse | You, or me with read access | Now |
| Read the key from the environment, `.env.example`, `.gitignore`, PR | Me, on `fix/stripe-key-from-env` | Now |
| Merge and deploy | You | After the rotation |
| Rewrite history, force-push, GitHub Support for cached refs | Me, on your explicit approval | After the above |
| Push protection, pre-commit scanning, branch protection | You approve, I set up | This week |
