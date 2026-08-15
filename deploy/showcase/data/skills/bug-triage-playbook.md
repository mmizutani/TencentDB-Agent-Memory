---
name: bug-triage-playbook
description: Consistently triage incoming bug reports by severity, enforce report completeness, route them, and resolve severity disputes with QA.
---

# Bug Triage Playbook

## When to use
Use when a batch of bug reports arrives (e.g. right after a release) or whenever an individual report needs a severity classification, routing decision, or dispute resolution between reporter and QA. Trigger examples: "How do we triage these bugs?", "What severity is this issue?", "QA disagrees with the reported severity."

## When not to use
- Do not use for feature requests, design proposals, or non-bug tickets — route those to a separate intake process.
- Do not use to actually fix bugs; this skill only classifies, routes, and governs the triage decision.
- Do not use for one-off incident response where the issue is already confirmed P0 in production (go straight to the on-call page); this skill is for the steady-state triage queue.

## Required inputs
- The bug report(s) to triage (description, reported severity if any).
- Access to the issue tracker where reports live and where tasks get created.
- Knowledge of who is on-call, the QA owner, and the current sprint scope.
- Product context needed to judge impact (affected user base, existence of workarounds).

## Workflow
1. For each report, classify severity using the matrix in Decision rules.
2. Check the report is complete: minimal reproduction steps, expected vs actual behavior, environment (version, OS/browser), and a one-line severity justification.
3. If the report is missing any required field, return it to the reporter for completion before triaging (unless it is clearly P0, in which case escalate immediately and fill gaps while it is being handled).
4. Assign the final severity and record the one-line justification on the ticket.
5. Route P0/P1 to the Implementation Builder with a linked task; schedule P2 into the current sprint; put P3 in the backlog for the next minor release.
6. If QA re-classifies a report, apply the dispute rules below and notify the reporter the same day.

## Decision rules
Severity matrix:
- P0 — production down, data loss, or security breach: page on-call immediately, fix now via hotfix channel.
- P1 — core feature broken for many users with no workaround: fix within 24 hours; blocks the next release.
- P2 — feature broken but a workaround exists, or few users affected: schedule into the current sprint.
- P3 — cosmetic, docs, or minor UX issues: backlog; batch into the next minor release.

Severity ownership and disputes:
- Reporter severity is only a suggestion; QA owns the final classification.
- Upgrades may happen at any time without approval.
- Downgrades require a written reason on the ticket and must never happen silently — notify the reporter the same day.

## Output format
For every triaged report, produce a ticket with:
- Severity (P0–P3) plus a one-line justification.
- Minimal reproduction steps, expected vs actual behavior, environment (version, OS/browser).
- Routing decision: on-call/hotfix, 24h fix, current sprint, or backlog.
- For downgrades: the written QA reason and confirmation that the reporter was notified the same day.

## Validation
- Every report has all required fields and a severity justification before it is considered triaged.
- No downgrade is recorded without a written reason and same-day reporter notification.
- P0/P1 items have a linked task assigned to the Implementation Builder (or on-call for P0).
- Triage queue is empty or every item has a severity + routing decision.

## Pitfalls
- Treating reporter severity as final — QA owns classification; a downgrade without notification is a process violation.
- Triaging incomplete reports — missing reproduction steps or environment makes the severity guess unreliable.
- Delaying P0 classification because the report is incomplete — escalate first, fill gaps in parallel.
- Confusing "few users affected" (P2 if a workaround exists) with "many users, no workaround" (P1).
- Skipping the one-line justification, which makes later severity disputes impossible to audit.
