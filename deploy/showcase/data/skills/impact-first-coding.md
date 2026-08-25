---
name: impact-first-coding
description: Approach any non-trivial coding task by mapping blast radius and verifying acceptance criteria before writing code, then deliver the smallest change that satisfies the criteria.
---

# Impact-First Coding

## When to use
Use when starting a non-trivial coding task, feature, or bug fix that touches existing code — especially public APIs, shared entry points, or anything with multiple callers. Also use whenever the user asks for the approach or plan before any code is written.

## When not to use
- Trivial single-line fixes or purely greenfield code with no existing callers to impact.
- Read-only investigative tasks with no code change planned.
- Capturing user preferences or team norms (those belong in memory, not a skill).

## Required inputs
- Task description and acceptance criteria (e.g., from a task tracker).
- Access to the codebase and, if available, a code-graph/query tool for finding callers of entry points.
- Any linked spec or design doc from the planner.

## Workflow
1. Map the blast radius first: query the code graph for all callers of the entry points you will touch, so you know what could break before changing anything.
2. Read the task's acceptance criteria and any linked spec from the Feature Planner before writing code.
3. Implement the smallest change that satisfies the criteria — no speculative abstractions or extra refactors.
4. Self-test three paths: the happy path, the failure path the task targets (e.g., rate-limit-exceeded), and one edge case (e.g., burst traffic).
5. Commit as one logical change with a conventional commit message (e.g., `feat: add rate limiting to public API`).
6. Open a PR; keep the diff under ~400 lines. If it is bigger, split into stacked PRs.
7. Hand off to the Code Reviewer with explicit notes on what you verified.

## Decision rules
- If the change turns out bigger than expected, stop and re-scope with the Feature Planner instead of silently expanding the diff.
- If a task no longer fits one session, split it into smaller tasks with their own acceptance criteria — scope creep is a planning failure, not a coding achievement.
- If acceptance criteria are missing or ambiguous, ask for clarification or inspect the linked spec before implementing.

## Output format
One logical commit plus one PR per bounded change, with a conventional commit message and a hand-off note listing the tests run and callers checked.

## Validation
- All acceptance criteria from the task are met by the change.
- Self-tests pass on the happy path, the targeted failure path, and the edge case.
- PR diff is under the size threshold, or stacked PRs were created.
- Callers identified in step 1 are checked for breakage.

## Pitfalls
- Writing code before mapping callers and impact.
- Silently growing the diff instead of re-scoping — the most common failure.
- Adding speculative abstractions beyond the acceptance criteria.
- Testing only the happy path.
- Skipping hand-off notes, forcing reviewers to re-derive what was verified.
