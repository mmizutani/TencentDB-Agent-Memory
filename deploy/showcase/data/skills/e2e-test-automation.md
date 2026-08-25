---
name: e2e-test-automation
description: Design, rebuild, or rescue a slow/flaky end-to-end test suite by mapping user journeys, enforcing test pyramid discipline, and applying a flakiness budget with fix-vs-delete rules.
---

# E2E Test Automation

## When to use
Use when a team needs to build, rebuild, or overhaul an end-to-end (e2e) test suite, when the suite has become slow or flaky, or when deciding how to handle an intermittently failing e2e test.

## When not to use
- Unit or integration test design — push coverage down instead.
- Bug report triage and routing (see `bug-triage-playbook`).
- One-off test debugging for a specific product — this skill is about suite-level method, not a particular test's root cause.

## Required inputs
- The set of user journeys / product goals the suite is meant to protect (or permission to interview the product owner to define them).
- Current test inventory and CI setup (which jobs/pipelines run e2e and when).
- Any acceptance criteria or linked tickets for the flows under test.

## Workflow
1. Map user journeys first. Each journey becomes one e2e test from login (or entry point) to outcome, named after the user goal, not the click path.
2. Apply pyramid discipline: keep e2e only for cross-component flows; anything testable at unit or integration level moves down to those layers.
3. Establish a flakiness budget: any intermittently failing test is quarantined within one week; quarantined tests get fixed or deleted, never ignored.
4. Enforce determinism: seed data through APIs, never through the UI; never assert on timing; retry only network calls.
5. Place e2e in CI to run nightly and on the merge queue, not on every push.
6. Require a linked bug or acceptance criterion for every new e2e test — no speculative coverage.

## Decision rules
- Fix a flaky test if the journey is a revenue path or onboarding flow.
- Delete a flaky test if no one can link an acceptance criterion to it — a flaky test that cannot justify its existence is worse than no test at all; it trains the team to ignore red.
- If a test is quarantined, schedule a concrete fix-or-delete decision rather than letting it linger.

## Output format
A suite design or refactor plan covering: journey map with one test per journey, pyramid placement of each scenario, flakiness budget policy, determinism rules, CI schedule, and the coverage requirement (linked bug or acceptance criterion). When triaging an individual flaky test, produce a fix-or-delete recommendation with the supporting criterion.

## Validation
- Every test maps to a named user journey and a linked bug or acceptance criterion.
- No e2e test duplicates logic covered at a lower layer.
- No test asserts on timing; all data seeding happens via API.
- Quarantined tests have an owner and a dated fix-or-delete decision.

## Pitfalls
- Writing tests named after click paths instead of user goals — they break on any UI change.
- Adding e2e coverage for pure unit/integration concerns — this is what makes suites slow.
- Letting flaky tests accumulate in the suite instead of quarantining them.
- Seeding state through the UI (slow, brittle) instead of APIs.
- Running e2e on every push — it burns CI time and increases flake exposure.
- Writing speculative tests with no linked criterion — they get deleted later.

## Supporting files
None.
