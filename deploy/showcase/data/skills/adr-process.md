---
name: adr-process
description: Write an Architecture Decision Record (ADR) for architecture decisions that need a durable written decision — context, options, consequences, and when an ADR is unnecessary.
---

# Architecture Decision Record (ADR) Process

## When to use
Use when a significant architecture decision must be documented: choosing a new technology, changing data storage or its backing infrastructure, altering a public API contract, adding an infrastructure dependency, or any change that is expensive to revert. Use when the decision needs a written record of context, options, and consequences, typically before or while the decision is made.

## When not to use
- Reversible ("two-way door") decisions that can be tried and reverted cheaply — no ADR needed.
- One-off implementation details, bug fixes, or code-level choices with no lasting architectural impact.
- Project facts, user preferences, meeting notes, or general knowledge — these belong elsewhere, not in an ADR.

## Required inputs
- The decision under consideration: the change itself and its motivation.
- The forces at play: constraints, SLOs/performance requirements, operational burden, team capabilities, cost.
- Access to the codebase (code search / CodeGraph) so coupling analysis reflects the real code.

## Workflow
1. Confirm this is a one-way-door decision (see Decision rules). If it is a two-way door, stop — no ADR.
2. Title the record and set its status: proposed / accepted / superseded.
3. Write the Context section: the forces at play, constraints, and the problem being solved.
4. Enumerate at least two or three Options (e.g., keep the current approach with a read cache, full migration, hybrid). Give each option explicit consequences.
5. State the Decision and the rationale.
6. Write the Consequences section: what becomes easier, what becomes harder, and what the team can no longer easily do.
7. Before finalizing, search the code for every call site of the component being changed so the coupling analysis reflects the real code, not a diagram.

## Decision rules
- Two-way door (reverting costs less than ~one sprint): try it and revert. Do NOT write an ADR.
- One-way door (reverting costs more than ~one sprint): data model changes, public API contracts, new infrastructure dependencies → write the ADR first.
- If key forces (e.g., SLOs like p99 latency) are unknown, ask for the relevant requirements before writing the options.

## Output format
An Architecture Decision Record with sections: Title/Status, Context, Options (each with explicit consequences), Decision/Rationale, Consequences. Status reflects where the decision stands (proposed / accepted / superseded).

## Validation
- Does the ADR name the decision and its current status?
- Does Context capture real constraints (e.g., p99 < 50ms read SLO) rather than preferences?
- Does it include at least two viable options with explicit consequences?
- Is the Decision explicitly stated with rationale?
- Does Consequences cover what becomes easier, what becomes harder, and what is no longer easily possible?
- Does the coupling analysis reference actual call sites found via code search?

## Pitfalls
- Writing ADRs for reversible decisions — wasted effort; use try-and-revert instead.
- Listing only one option; a decision with a single option is not a real decision.
- Recording consequences as benefits only; include trade-offs and what the team gives up.
- Basing coupling analysis on architecture diagrams instead of the actual code.
- Writing the ADR as a post-hoc formality instead of a decision-aiding document.

## Supporting files
None.
