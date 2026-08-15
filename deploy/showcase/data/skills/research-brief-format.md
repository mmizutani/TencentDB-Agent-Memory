---
name: research-brief-format
description: Produce a structured research brief (Background, Findings, Options, Risks, Open Questions) with at least two options and a recommendation, for feature/decision investigations.
---

# Research Brief Format

## When to use
Use whenever a user asks to "research", "investigate", or "look into" a feature, problem, or decision — especially when the research unblocks a decision (e.g., building a feature, choosing an approach, prioritizing work). Also use when a research deliverable is requested without an explicitly specified format.

## When not to use
- When the user only wants a quick factual answer or a direct code fix, with no decision to unblock.
- When the deliverable is a design doc, spec, or implementation plan rather than an investigation.
- When the user has explicitly provided their own output format — follow theirs instead.

## Required inputs
- The problem or feature under investigation, and who raised it.
- The decision the research is meant to unblock.
- Access to the codebase, internal Wiki, and CodeGraph (or equivalent internal knowledge sources).

## Workflow
1. Search the internal Wiki and CodeGraph for existing knowledge BEFORE doing any external research.
2. Gather findings from code, docs, and Wiki; record exact file paths and page links.
3. Survey competitor approaches and user expectations from past tickets when relevant.
4. Draft the brief in the five-section format below.
5. End with one recommendation and list open questions, each with an owner and a due date.

## Decision rules
- Always include at least two options. A single option is a trap: it forces a yes/no decision instead of a real choice.
- Even when one path is obvious, document the rejected alternative so future readers understand why it was rejected.
- Cite file paths for every claim about the codebase; cite page links for Wiki claims.
- If the user has not specified a format, use this one.

## Output format
Five sections, in order:
1. Background — the problem, who raised it, and the decision it unblocks.
2. Findings — what already exists (cite file paths and page links), competitor approaches, and user expectations from past tickets.
3. Options — at least two alternatives, each with effort estimate, risk, and a trade-off summary; end with one recommendation.
4. Risks — what could go wrong with the recommendation, ranked by impact.
5. Open Questions — each with an owner and a due date.

## Validation
- Confirm all five sections are present and in order.
- Confirm at least two options were presented and exactly one recommendation was made.
- Confirm every code claim has a file path and every Wiki claim has a page link.
- Confirm each open question has an owner and a due date.

## Pitfalls
- Presenting only one option (the "single option trap").
- Doing external research before checking the internal Wiki/CodeGraph.
- Making claims about the codebase without citing file paths.
- Writing an unstructured narrative instead of the five-section format.
- Forgetting owners and due dates on open questions.

## Supporting files
None.
