---
name: release-checklist
description: Run the standard pre-release, deployment, and post-release verification checklist for a production release.
---

# Production Release Checklist

## When to use
Use this skill whenever a production release is being prepared or executed — a version bump going to production (minor, major, or patch). It covers pre-release verification, the deployment itself, post-deploy monitoring, and rollback handling. Trigger examples: "walk me through the release checklist", "we are about to release X.Y.Z", "start the release process".

## When not to use
- Feature development, code review, or CI troubleshooting outside a release context.
- Incident response after a release has already failed (use the rollback plan instead of starting the checklist from scratch).
- Internal/staging-only deployments that do not affect production users (adapt or skip steps accordingly).
- Recording release history facts (that is a memory action, not part of this workflow).

## Required inputs
- Target version number being released (e.g. v2.3.0) and the release branch name.
- The milestone/ticket tracker containing the issues and PRs slated for this release.
- Previous stable image tag (for rollback) and the rollback/reverse-migration script.
- Monitoring dashboard access (error rate, p95 latency, queue depth) and alert thresholds.
- Smoke test suite and full regression suite availability.

## Workflow
1. Verify all P0/P1 issues in the release milestone are closed; escalate any open blockers before proceeding.
2. Confirm the CI pipeline is green on the release branch for the last commit.
3. Run the full regression suite in staging and obtain QA sign-off.
4. Confirm the Code Reviewer approved every PR included in the release (no unapproved merges).
5. Write release notes: features, fixes, known issues, and upgrade steps.
6. Snapshot the database and rehearse the rollback script against the staging snapshot.
7. Announce the deployment window in the team channel and freeze merges to the release branch.
8. Deploy in a low-traffic window; monitor error rate, p95 latency, and queue depth for 30 minutes.
9. If any metric breaches threshold within 30 minutes, execute the rollback plan immediately.
10. Record what shipped, when, and which metrics to watch (e.g. in team memory).

## Decision rules
- If any P0/P1 issue in the milestone is still open, do not proceed to deployment — resolve or explicitly defer it first.
- If the rollback script was not rehearsed against the staging snapshot before release, the release is BLOCKED — no exceptions.
- If any monitored metric (error rate, p95 latency, queue depth) breaches its threshold within 30 minutes post-deploy, execute the rollback plan immediately rather than debugging in place.
- If the regression suite is not green or QA has not signed off, hold the release.

## Output format
- A checklist report confirming each step completed (or blocked), plus the release notes.
- The rollback plan (previous stable image tag, reverse migration command, smoke test command) stated explicitly.
- A record of what shipped, when, and which metrics to watch.

## Validation
- Every checklist step is marked complete with evidence (CI link, QA sign-off, review approvals, rehearsal run logs).
- The rollback script ran successfully on the staging snapshot at least once before deploy.
- Post-deploy monitoring window of 30 minutes completed with all metrics within thresholds, or rollback executed.
- Release notes cover features, fixes, known issues, and upgrade steps.

## Pitfalls
- Skipping the rollback rehearsal "because the change is small" — the rehearsal is mandatory, not optional.
- Deploying during peak traffic or without announcing a merge freeze, which can pull unreviewed code into the release.
- Rolling back without the rehearsed reverse migration, causing data inconsistency.
- Stopping monitoring before the 30-minute window elapses; metric breaches often surface late.
- Forgetting to record what shipped and which metrics to watch, leaving no audit trail for future releases.

## Supporting files
None.
