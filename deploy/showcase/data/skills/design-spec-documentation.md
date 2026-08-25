---
name: design-spec-documentation
description: Choose the right design documentation tier (ADR, design doc, spec) for a proposed change and produce it — tier selection rules, per-tier structure, and required header metadata.
---

# Design Documentation Standard

## When to use
Use when a change needs written design documentation and the right tier must be chosen and produced: an architecture decision, feature-scale work that touches multiple services or adds a dependency, or an interface contract other teams build against. Use whenever asked to write, review, or classify design documentation.

## When not to use
- Small, reversible changes that fit in a PR description — do not produce a document.
- Writing the ADR tier in depth — use the `adr-process` skill for the ADR writing procedure.
- User-facing product docs, READMEs, or API reference docs generated from code.
- Personal notes, team preferences, or one-off meeting summaries — not design documentation.

## Required inputs
- The nature of the change: a decision, a feature-scale change, or an interface contract.
- Whether the change touches two or more services and whether it adds a dependency.
- Whether other teams will build against the interface.
- The owner and reviewers for the document.

## Workflow
1. Classify the change into a tier using the Decision rules below. If it belongs in a PR description, stop and say so.
2. Create the document with the header metadata: owner, reviewers, status (draft / review / accepted), last-updated.
3. Fill in the tier-specific structure from Output format.
4. Set status to `review` and collect reviewer feedback.
5. After acceptance, set status to `accepted` with the acceptance date; watch the archive rule for stale design docs.

## Decision rules
- ADR — write when the change is a one-way-door architecture decision (see `adr-process` for the full procedure).
- Design doc — write when the change touches two or more services OR adds a dependency.
- Spec — write when defining an interface contract that other teams build against.
- Anything smaller — belongs in the PR description, not a document.
- If the change type is ambiguous, ask whether other teams depend on the interface and how many services are touched before choosing a tier.

## Output format
- ADR: context, options considered, decision, consequences (details in `adr-process`).
- Design doc: Problem; Goals and Non-goals; Current architecture; Proposed design with diagram; Alternatives considered; Rollout plan (feature flags, migrations); Observability; Open questions.
- Spec: exact schemas, error codes, invariants, worked examples.
- Every document carries header metadata: owner, reviewers, status (draft / review / accepted), last-updated.

## Validation
- The chosen tier matches the Decision rules (ADR / design doc / spec / PR description).
- All required header metadata fields are present.
- Design doc contains all eight required sections; spec contains schemas, error codes, invariants, and worked examples.
- Design docs older than two releases without acceptance are auto-archived.

## Pitfalls
- Writing a full design doc for a small change that belongs in a PR description.
- Choosing ADR for reversible (two-way door) decisions.
- Writing a spec without exact schemas, error codes, and invariants.
- Omitting header metadata (owner/reviewers/status/last-updated), which makes the doc lifecycle unmanageable.
- Duplicating ADR process detail here — delegate to `adr-process` instead.

## Supporting files
None.
