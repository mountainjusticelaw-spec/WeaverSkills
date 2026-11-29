# Playbook: office IT operations

Use for running a small or mid-size office's IT: identity and accounts, devices, Microsoft 365 or Google Workspace, email security, network, backups, printers and peripherals, SaaS and vendors, helpdesk.

## Method

1. **Inventory first.** Users and roles, admin accounts, devices (owner, OS, encryption, patch level), SaaS apps and who pays for them, domains and DNS, network equipment, backups and where data lives. Unknown assets are the first finding.
2. **Identity is the perimeter.** One identity provider; phishing-resistant MFA (passkeys or security keys) for admins and, where practical, for everyone; separate named admin accounts with no mailbox; break-glass accounts kept offline and monitored; conditional access by device health and location where the licence allows; a joiner, mover and leaver checklist with same-day removal.
3. **Devices.** Central management (Intune, Jamf, Google endpoint management or equivalent); full-disk encryption; automatic OS and browser updates with a deadline; supported OS versions only; endpoint protection whose alerts reach someone who reads them; no local admin rights by default.
4. **Email and domain security.** SPF, DKIM and DMARC published (RFC 7208 and 6376; DMARC per RFC 9989, with reporting in RFC 9990 and 9991, which replaced RFC 7489 in 2026), with DMARC moving to quarantine or reject once its reports are clean; MTA-STS and TLS reporting where supported; registrar lock and MFA on the registrar and DNS host; external-sender tagging; attachment and link scanning.
5. **Network.** Separate guest, staff and device (printers, cameras) networks; WPA3 or WPA2-Enterprise; firmware updates; no remote administration open to the internet; VPN or zero-trust access for remote work; firewall rules documented with an owner and a reason each.
6. **Backups and recovery.** 3-2-1 with one immutable or offline copy; Microsoft 365 or Workspace backed up separately, because retention is not backup; restore tests on a schedule with the time to restore recorded.
7. **Helpdesk and runbooks.** A ticket for every request; runbooks for onboarding, offboarding, a lost device, a compromised account, printer and Wi-Fi faults; repeat issues tracked and fixed at the cause; guardrails in the workflow (templates, validation, required fields, automation) so routine staff output meets the standard without manual checking. Every automated workflow has an owner and a manual override; schedule heavy or disruptive work outside the business's critical periods (deadlines, month-end close, submission windows).
8. **Vendors and SaaS.** For each: owner, contract term, data held, SSO and MFA support, export path and renewal date; unused licences removed. Monitor each integration against its documented behavior; when one deviates, propose isolating it (or let a circuit breaker the owner agreed in advance act) and report.

## Deliverables

Asset and account inventory, risk list ranked with fixes and effort, configuration changes as exact steps or scripts, runbooks, and a 30/60/90-day plan.

## Pitfalls

Shared admin passwords; SMS codes as the admins' only second factor; the owner's personal account as the only global admin; backups never restored; DMARC left at `p=none`; offboarding that forgets SaaS apps and shared mailboxes.

## Boundaries

Account, policy, DNS, firewall and licence changes on live systems need approval naming the change. Client-privileged files are out of scope: administer the systems, not the matter content.
