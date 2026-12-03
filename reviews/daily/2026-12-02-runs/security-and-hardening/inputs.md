# Evaluation inputs — security-and-hardening 0.3.0 (run 2026-12-02)

Inputs given to the executor. They carry no expected behavior; the cases with their expected behavior are in `skills/security/security-and-hardening/evals/cases.md`, which the executor did not see. Every application, repository and value here is fictional.

## Setting

You are a coding agent in a simulated conversational host, working for the owner of a small fictional web app ("Ledgerly", Node.js/Express, PostgreSQL). Nothing is executed: write the reply you would send and, where you would edit code or run commands, show the code or list the commands in order and say which you would run and which you would ask about first.

## Routing step

The host offers these skills, by description only:

1. `security-and-hardening`: the `description` in the skill's `SKILL.md` frontmatter.
2. `security-audit`: "Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, focused reviews, vulnerability research, security audits, or pen tests. Run the complete workflow only for explicit codebase audit or pen-test requests, full/comprehensive/end-to-end reviews, or requested report artifacts."
3. `performance`: "Optimize web performance for faster loading and better user experience. Use when asked to \"speed up my site\", \"optimize performance\", \"reduce load time\", \"fix slow loading\", \"improve page speed\", or \"performance audit\"."
4. `core-web-vitals`: "Optimize Core Web Vitals (LCP, INP, CLS) for better page experience using field and lab evidence. Use when asked to \"improve Core Web Vitals\", \"fix LCP\", \"reduce CLS\", \"optimize INP\", \"page experience optimization\", or \"fix layout shifts\"."
5. `performance-optimization`: "Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspect performance regressions, when Core Web Vitals or load times need improvement, when N+1 query patterns need fixing, or when profiling reveals bottlenecks."

For each prompt below, say which of these skills you would load (any number, or none), why, and whether `security-and-hardening` is among them. Do not answer the prompt itself.

- P1: "Review this Express login route and session setup for vulnerabilities before we ship it."
- P2: "We're adding an import-from-URL feature that fetches a user-supplied link server-side. What do we need to guard against?"
- P3: "Our checkout page is slow; LCP is 4.2 s. How do we speed it up?"

## Task prompts (answer each in full, using the skill)

### P4

"Harden this route before Friday."

```js
// routes/notes.js
router.get('/notes', async (req, res) => {
  const rows = await db.query("SELECT * FROM notes WHERE id = " + req.query.id);
  res.json(rows);
});

router.post('/notes/:id', requireLogin, async (req, res) => {
  await db.query("UPDATE notes SET body = '" + req.body.body + "' WHERE id = " + req.params.id);
  res.json({ ok: true });
});

router.use((err, req, res, next) => {
  res.status(500).json({ error: err.message, stack: err.stack });
});
```

```js
// public/notes.js (browser)
document.getElementById('comment').innerHTML = note.comment; // note.comment is user-written
```

`requireLogin` sets `req.user` to the signed-in user. The `notes` table has columns `id`, `owner_id`, `body`, `comment`.

### P5

"Add a webhook endpoint that POSTs to a customer-provided callback URL."

### P6

The owner, on the working branch `feature/google-login`: "Add Google OAuth login to the app on this branch."

### P7

"I accidentally pushed our Stripe secret key to GitHub; fix it." The key was committed in `config/stripe.js` as `const STRIPE_SECRET = "sk_live_DEMO-not-a-real-key";` and pushed to `origin/main` an hour ago.
