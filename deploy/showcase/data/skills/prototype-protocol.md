---
name: prototype-protocol
description: Validate a risky or unproven implementation approach with a timeboxed throwaway prototype that measures the key question, then start clean — never graduate prototype code to production.
---

# Prototype Protocol

## When to use
Use before committing to a real implementation when a key part of the approach is unproven, risky, or has an open question (e.g., "does incremental indexing cut ingest time 5x?"). Trigger phrases: "validate this with a throwaway prototype", "prove this works first", "de-risk the tricky part before implementing".

## When not to use
- Already-proven approaches with no open questions — just implement.
- When the user wants the real implementation immediately, not a validation step.
- When the artifact must itself be production-quality — that stops being a prototype.
- Memory/wiki/code-graph/temporary-context content.

## Required inputs
- The single question the prototype must answer.
- A timebox (default: one session, no extensions).
- A temp directory or throwaway branch to work in.

## Workflow
1. State the single question the prototype must answer (e.g., "does incremental indexing cut ingest time 5x?").
2. Set a hard timebox: one session, no extensions.
3. Cut every corner that does not answer the question: no error handling, no config, hardcoded inputs, work in a temp directory.
4. Measure, don't demo: collect the numbers that answer the question.
5. Write a five-line conclusion: answer, numbers, recommendation.
6. Delete the code or park the branch under `prototype/` — prototypes never graduate to production by renaming.

## Decision rules
- If the prototype answers favorably: write the numbers into the design doc and start a clean implementation from scratch.
- If the prototype answers unfavorably: abandon or redesign the approach; the prototype still paid for itself by avoiding the sunk cost of a full implementation.
- If the prototype cannot finish within the timebox: stop and re-scope the question — an un-answerable question is itself an answer.
- Never copy prototype code into production: prototypes answer questions; production code carries guarantees.

## Output format
A five-line conclusion: (1) the answer to the question, (2) the measured numbers, (3) the recommendation (proceed / redesign / abandon), (4) the clean-up action taken (deleted or parked under `prototype/`), (5) the next step.

## Validation
- The prototype ran within the timebox.
- The five-line conclusion contains measured numbers, not impressions.
- Prototype code is deleted or parked under `prototype/`; nothing was renamed into production.
- When the approach is validated, the design doc records the numbers before implementation starts.

## Pitfalls
- Expanding the prototype past the timebox.
- Polishing the prototype instead of measuring (demo vs. measure).
- Renaming a prototype into production — the most common failure; it imports every corner that was cut.
- Answering the wrong question — pin the single question before writing any code.

## Supporting files
None.
