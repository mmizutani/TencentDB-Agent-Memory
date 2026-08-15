---
name: comprehensive-code-review
description: Review a pull request through four lenses - code quality, adversarial failure hunting, spec conformance, and agent-skill impact - and report blocking issues first.
---

# Comprehensive Code Review

## When to use

Use when asked to review a PR "completely", "on all fronts", before merging risky changes, or whenever a PR touches agent skills, instruction files, or crosses service boundaries. Also the default when the requester is unsure which review they need.

## When not to use

- Quick style-only sanity checks (use plain code review).
- Reviewing a design document rather than a diff.
- Automated CI bot reviews that only gate on mechanical checks.

## Required inputs

- The diff (or PR reference) with file-level context.
- The task's acceptance criteria and, if available, the PRD's non-goals.
- For skill changes: the current skill library listing to detect conflicts.

## Workflow

1. **Code review lens** - correctness, test coverage, error handling, performance, readability. Standard checklist first so mechanical issues never masquerade as deep findings.
2. **Adversarial lens** - construct at least one concrete failure scenario: malicious inputs, race conditions, resource exhaustion, failure cascades. "How does this break?" beats "what does this do?"
3. **Spec-conformance lens** - diff the change against acceptance criteria and non-goals. Flag both missing requirements and scope creep with references to the criterion violated.
4. **Skill lens** - if the PR modifies agent skills or instruction files, check trigger boundaries, validation steps, and conflicts with existing skills in the library.
5. Compose the review: blocking issues first with line refs and proposed fixes, then non-blocking comments, then a one-line verdict.

## Decision rules

- Blocking = correctness bug, security hole, missing acceptance criterion, or skill conflict. Style is never blocking.
- If you cannot construct a concrete failure scenario for an issue, it is a comment, not a block.
- Scope creep gets flagged even when the extra code is good - route it to a new task instead.
- A skill conflict blocks the PR until triggers are disambiguated.

## Output format

Ordered review comment: **Blocking** (line ref, failure scenario, proposed fix), **Non-blocking** (suggestions), **Verdict** (one line: approve / approve-with-comments / request-changes).

## Validation

- Every blocking issue names a concrete failure scenario.
- Every acceptance criterion is either satisfied or explicitly flagged.
- At least one adversarial scenario was attempted and documented.
- Skill changes include a conflict check against the existing library.

## Pitfalls

- Reviewing only the diff and missing spec violations that live in what was NOT changed.
- Vague blocks ("this seems risky") without a failure scenario.
- Treating scope creep as generosity instead of a conformance violation.
- Skipping the skill lens on instruction-file changes because they "aren't code".
