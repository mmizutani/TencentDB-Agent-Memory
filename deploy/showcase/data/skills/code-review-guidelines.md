---
name: code-review-guidelines
description: Apply the team's PR review standards — review dimensions, blocking rules, and comment style — when reviewing a pull request or code change.
---

# Code Review Guidelines

## When to use
Use this skill whenever reviewing a pull request, merge request, or any proposed code change that requires a formal review decision (approve vs. request changes). Also use it as a self-check list before a developer submits their own PR.

## When not to use
- Do not use for general debugging, architecture design, or code generation tasks.
- Do not use for reviewing documents, config-only diffs, or process discussions — this is scoped to code changes with acceptance criteria and tests.
- Do not use for storing per-project style preferences; those belong in project docs or memory.

## Required inputs
- The diff or PR to review.
- The task's acceptance criteria (what the change is supposed to accomplish) and the PRD's stated non-goals.
- Access to the test suite and CI results (to verify new logic is covered).
- Any migration notes or changelog requirements for API/schema changes.
- If the change touches agent skills or instruction files, the current versions of those files.

## Workflow
1. Read the change against its acceptance criteria — confirm the change actually satisfies the task, not just that it compiles.
2. Scan the diff for the seven review dimensions (see Decision rules) and note findings per dimension.
3. Run an adversarial pass: for each notable change, ask how it breaks — malicious inputs, race conditions, resource exhaustion, failure cascades — and construct at least one concrete attack or failure scenario per review.
4. Run a spec-conformance pass: diff the change against the acceptance criteria and the PRD's non-goals; flag both missing requirements and scope creep.
5. If the change touches agent skills or instruction files, review those files' trigger boundaries, validation steps, and conflicts with existing skills.
6. Classify each finding as blocking or non-blocking (see Decision rules).
7. For each blocking finding, write a comment that cites the line, explains the risk, and proposes a concrete fix.
8. Split diffs over 400 lines into reviewable chunks rather than reviewing as one blob.
9. Re-check after author revisions: confirm every blocking comment was addressed before approving.
10. Approve only when zero blocking comments remain.

## Decision rules
- Review all seven dimensions: Correctness, Tests, Security, Performance, Error handling, Compatibility, Readability.
- Blocking means a correctness bug, a security hole, a missing acceptance criterion, or a skill conflict. Style is never blocking.
- If you cannot construct a concrete failure scenario for a finding, it is a comment, not a block.
- Block (request changes) when:
  - new logic has no tests, or there is no failing-case test covering the new behavior;
  - error paths are unhandled;
  - any security issue exists (injection risks, missing authorization on new endpoints, secrets committed);
  - API or schema changes are breaking and ship without migration notes;
  - a change omits a stated acceptance criterion or sneaks in scope beyond the PRD's non-goals.
- Never block on style-only feedback — suggest it and move on.
- Performance concerns block only when concrete (e.g., N+1 queries, unbounded loops over user-controlled input); speculative micro-optimizations are non-blocking suggestions.
- If acceptance criteria are missing, ask the author for them before completing the review.

## Output format
- One review verdict per PR: Approve or Request Changes.
- Order the output: blocking issues first (each with line refs and a proposed fix), then non-blocking comments, then a one-line verdict.
- Comments as inline notes; every blocking comment must be actionable: cite the line, explain the risk, propose a concrete fix.
- Keep the final summary short: the verdict and a list of any non-blocking suggestions.

## Validation
- The review is complete when every finding is classified, every blocking finding has an actionable comment, and the verdict reflects the blocking count (zero blocking comments → approve).
- Cross-check the test list against the new logic to confirm the failing-case test requirement is actually met, not just claimed.
- Confirm each review constructed at least one concrete adversarial failure scenario and checked non-goals for scope creep.

## Pitfalls
- Approving with unresolved blocking comments.
- Blocking purely on style or preference.
- Commenting on a problem without a concrete fix, leaving the author to guess.
- Raising an issue with no concrete failure scenario and still marking it blocking.
- Skipping security/authorization checks on new endpoints.
- Missing backwards-compatibility or migration implications of schema/API changes.
- Reviewing a >400-line diff as one unreadable blob instead of chunking it.
- Ignoring non-goals and allowing silent scope creep past the PRD.

## Supporting files
None.
