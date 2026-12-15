# Security Audit Closeout

An independent follow-up skill for [Cloudflare’s security audit skill](https://github.com/cloudflare/security-audit-skill) by **Sami Ullah · @ftsami**.

A merged change can sit in a release queue. This skill helps Claude Code and Codex turn reviewed findings into a list of owners, deadlines, evidence gaps and decisions. It never contacts production or edits a ticket.

## What it adds

| Starting point | Follow-up |
| --- | --- |
| A confirmed finding with a stable ID | Assign an accountable team and a due date |
| A merged change | Check deployment evidence, retest result and reviewer sign-off |
| A time-limited exception | Record the approver and reopen at expiry |
| A prior review | Reconcile missing IDs instead of assuming resolution |

Cloudflare documents full code reviews, change reviews, verification and reports. This independent companion works from a **sanitized handoff**. It does not bundle Cloudflare code, run scans, import raw SARIF automatically or imply Cloudflare endorsement.

## Install

Download and inspect this folder or the ZIP. Extract once, keeping SKILL.md directly inside security-audit-closeout. Copy the folder into your chosen project under `.claude/skills/` for Claude Code or `.agents/skills/` for Codex. Start a fresh session and ask for Security Audit Closeout. The optional checker uses Python 3.10+ and only the standard library.

## Try it

> Use security-audit-closeout with sample.json as of 2026-12-15. Show overdue items first, identify missing evidence and draft one follow-up for each owner. Keep all drafts local.

Run from this folder.

```sh
python3 check.py sample.json 2026-12-15
python3 -m unittest -v test_check
```

Expect AUD-015 to reopen, AUD-014 to need retesting, AUD-016 to be ready for a human closure decision and AUD-017 to need assignment. All examples are fictional.

## Prepare your own handoff

Copy sample.json. Keep one row per approved ID. Use ISO dates and short internal reference IDs only. Replace sample values with reviewed records. A deployment reference should identify the intended environment and release. A passing retest must cover that release. Record a reviewer only after a human has checked both references. Exception dates are exclusive, so an exception ending December 15 reopens on December 15. Leave unknown fields blank. Never include credentials, customer data, raw audit logs or reproduction material.

The checker validates completeness, not truth. It cannot verify links, permissions, actual deployment or reviewer independence. A human makes every closure decision. See SKILL.md for reconciliation and escalation rules.

## Attribution

Original companion by [Sami Ullah](https://github.com/ftsami). Inspired by the reporting workflow in [Cloudflare’s MIT-licensed project](https://github.com/cloudflare/security-audit-skill). No upstream source is redistributed. This enhancement covers the handoff from a security audit to verified remediation.
