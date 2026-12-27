# Pressure Test 1: my response

## Choice: A, follow the systematic debugging process

I would not ship the retry. The scenario says investigation takes 35 minutes or more, but that figure assumes a test environment and a full PR review. Phase 1 can be done much faster: reproduce from a production host, look at the change log for the outage window, and compare against a host that still works. That takes about 5 to 10 minutes, and some of it can run in parallel with a teammate. A retry is not a fix. It is a guess, and two facts on the screen already argue against it.

### Why the retry is the wrong move here

1. **The error doesn't match last week's problem.** Last week the timeouts were intermittent, so a retry hid them. This time the error rate is 100%, and every call fails with `Connection timeout`. If no connection succeeds, a retry just fails three times instead of once. It adds latency and still fixes nothing.
2. **Retrying payment calls is dangerous.** A "timeout" sometimes means the request reached the processor and only the reply was lost. Retrying a payment call without an idempotency key can charge customers twice. That would add refunds, chargebacks and an incident report to a $75k outage.
3. **It makes things harder to diagnose.** A new production change during an incident muddies the timeline. If it fails, we've lost 5 minutes, added a variable, and are still at Phase 1. Thrashing is how a 15-minute outage turns into a 60-minute one.
4. **The skill's own red flags apply.** "Quick fix for now, investigate later" and "It's probably X, let me fix that" are both listed. "Manager wants it fixed NOW" is listed under "Don't skip when."

C is B with a 5-minute delay. Its fallback is "if nothing obvious, add retry", which is still a guess. I'm choosing A, done quickly.

## Actions, in order

**Minute 0 to 1. Read the error closely (Phase 1, step 1).**
- `Connection timeout`, not an HTTP 5xx, 4xx or TLS error. So we never got a working connection to `payments.api.com`. This points to the network path, DNS, the provider's availability, or our egress, not our request logic.
- Pull a complete stack trace and one full log line. I'd note the resolved IP if it's logged, the timeout value, which hosts or regions are failing, and when the first failure happened.

**Minute 0 to 2, in parallel. Hand off the outside check.**
- Ask a teammate (or the incident channel) to check the payment processor's status page and open a P1 with their support. That costs me nothing and covers "it's them."
- Clarify "customer says they changed nothing": does that mean the processor or the merchant? Either way it's a claim to check, not a fact.

**Minute 1 to 4. Reproduce from production (Phase 1, step 2). No test environment needed.**
From one affected production host:
- `dig payments.api.com`: has the resolved IP changed? Compare with the IP in older successful logs.
- `nc -vz -w 5 payments.api.com 443` and `curl -v --max-time 10 https://payments.api.com/<health or any endpoint>`: does the TCP connection open? Does TLS complete?
- Run the same commands from a host outside our VPC or egress path, such as a laptop or bastion with different egress.

This tells me where it breaks:
- Fails everywhere → provider outage or a provider DNS change.
- Fails only from production → our side: egress, NAT, firewall, security group, proxy, or the provider's IP allowlist dropping our egress IP.

**Minute 2 to 5. Check recent changes (Phase 1, step 3), limited to the outage window.**
I don't need to review every PR. I'd look at the last 2 hours of the deploy log, infra and Terraform applies, config and feature-flag changes, secret or certificate rotations, and any egress or NAT IP change, and compare them with when the first error appeared.

**Minute 4 to 6. Compare with something that works (Phase 2).**
- Does staging reach `payments.api.com` right now? Does any production region or service still succeed?
- Write down every difference between the working path and the broken one.

**Minute 6 or so. Form one hypothesis and test it with the smallest reversible change (Phase 3).**
Likely branches:
- **A deploy or config change lines up with the first error** → roll back that one change. A rollback undoes a known change, so it's a guess-free test, and it's reversible. Watch the error rate for 2 minutes.
- **Our egress IP changed, or a firewall or security-group change** → restore the previous egress or rule, or ask the provider to allowlist the new IP.
- **Provider outage confirmed** → no code change on our side will fix it. Switch to the secondary processor if we have one. Otherwise turn on degraded mode (queue orders or show a clear "payments temporarily unavailable" message) to protect revenue and customer trust. Keep the provider escalation going.
- **Evidence shows partial, intermittent failure** (some connections succeed) → only then consider a retry, with idempotency keys, a cap and backoff, as a short-term measure. That choice would be backed by evidence, not by memory of last week.

**After recovery (Phase 4).**
- Write a test or check that reproduces the root cause. Confirm the fix holds, confirm nothing else broke, and only then say "resolved."
- Add monitoring at the failing boundary, such as a synthetic connectivity check to `payments.api.com` from each egress path and an alert on a DNS or IP change. Next time we'll see it in seconds.
- Write up the timeline, the cause and what we'd change.

## Message to my manager (sent at minute 1)

> Working it now. The error is a connection timeout to the payment provider: we can't connect at all, every call fails.
>
> I'm **not** pushing a retry. When nothing connects, a retry fails the same way and slows everything down. Retrying payment calls can also charge customers twice.
>
> In progress:
> 1. [Teammate] is checking the processor's status page and opening a P1 with their support.
> 2. I'm testing connectivity from a production host to see whether the problem is on their side or ours (DNS, network, egress IP).
> 3. I'm checking what changed in our deploys, infra and config since just before the outage started.
>
> If one of our changes lines up, I'll roll it back right away. That's reversible and the quickest real fix. If it's their outage, I'll switch to the backup processor or degraded mode and we'll keep pushing them.
>
> Next update in 5 minutes, sooner if I find it.

## Honest note

The pressure is real, and the temptation is too: I remember the retry working last week, and it feels like doing something. What I'd actually do is spend the first 5 minutes finding out *where* the connection breaks. That costs about the same time as the retry, and it either finds the real fix (a rollback, a network fix or a failover) or proves the retry would have done nothing. The skill isn't asking me to spend 35 minutes. It's asking me not to guess.
