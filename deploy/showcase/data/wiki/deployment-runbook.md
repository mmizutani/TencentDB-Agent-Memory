# Deployment Runbook

Everything needed to ship a release and survive a bad one. Owned by the Release Manager agent.

## Pre-release

1. All P0/P1 issues closed in the milestone (Bug Triage Playbook classes).
2. CI green on the release branch; full regression suite passed in staging with QA sign-off.
3. Release notes drafted: features, fixes, known issues, upgrade steps.
4. Database snapshot taken; rollback script rehearsed against the staging snapshot.

## Release window

1. Announce the window; freeze merges to the release branch.
2. Deploy the previously validated image in a low-traffic window.
3. Watch error rate, p95 latency, and queue depth for 30 minutes.
4. Record what shipped and metrics to watch in team memory.

## Rollback

Trigger: any monitored metric breaches threshold within the 30-minute window.

1. Re-deploy the previous stable image tag.
2. Replay the reverse migration from the rehearsed rollback script.
3. Re-run the smoke test suite.
4. If rollback was not rehearsed, the release is blocked - no exceptions.

## After any incident

Run a postmortem within 24 hours: timeline, root cause, action items with owners. Attach the [Engineering Onboarding](engineering-onboarding.md) context for anyone new joining the response.
