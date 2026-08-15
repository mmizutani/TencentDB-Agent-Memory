---
name: prd-essentials
description: Write a scoped, testable Product Requirements Document (PRD) for a feature request, using a fixed 7-section structure and load-bearing non-goals.
---

# PRD Essentials

## When to use
Use when asked to write or review a Product Requirements Document for a feature (e.g. "bulk export", a new settings page, a reporting option). The trigger is any request to produce a PRD, product spec, or feature requirements document, or to decide what belongs in one.

## When not to use
Do not use for:
- Technical design docs, API specs, or implementation plans (those cover "how", PRD covers "what" and "why").
- Ticket/issue descriptions for a single bug or one-off task.
- Project background or domain knowledge that belongs in a wiki.
- Personal preferences or long-term user instructions (memory).

## Required inputs
- The feature request as stated by stakeholders.
- (Ideally) evidence of demand: support ticket counts, user feedback, sales requests, or usage data.
- Known target users or customer segments.
- Any metric or analytics that can serve as a baseline and target.
- Stakeholder suggestions that will need to be triaged into scope vs. non-goals.

## Workflow
1. State the problem first: who is hurt, how often, and with what evidence (e.g. "12 support tickets/month ask for CSV export").
2. Define target users and scenarios: enumerate the most common jobs the feature must serve (e.g. the three most frequent export jobs).
3. Write the proposed solution in one paragraph, with no implementation detail.
4. Define the success metric: baseline-to-target pairs (e.g. tickets drop below 2/month; 30% of pro users adopt the feature within 90 days).
5. Write acceptance criteria as testable statements the Feature Planner can turn directly into tasks.
6. List non-goals: what will explicitly NOT be built now, each with a one-line reason.
7. Record open questions with owners and target decision dates.

## Decision rules
- If a stakeholder suggestion does not serve the success metric, move it to Non-goals with a one-line reason — do not silently drop it or silently include it.
- If a PRD has no non-goals, treat it as incomplete: a wish list cannot be scoped by the Builder, and scope creep starts on page one.
- If acceptance criteria cannot be read as pass/fail tests, rewrite them until they can.
- If evidence of demand is missing, note it as an open question with an owner rather than inventing numbers.

## Output format
A PRD document with the seven sections in the order above: Problem, Target users and scenarios, Proposed solution, Success metric, Acceptance criteria, Non-goals, Open questions. Use short sections; acceptance criteria as bulleted testable statements.

## Validation
- Every non-goal has an explicit reason attached.
- Every acceptance criterion is testable (pass/fail) without implementation knowledge.
- Success metrics are baseline → target pairs with a time bound.
- The proposed solution contains no implementation detail (no tech stack, libraries, or architecture).
- Open questions all have owners and dates, or are explicitly deferred.

## Pitfalls
- Starting with solution design instead of the problem and evidence.
- Letting the PRD grow into a wish list: every suggestion that does not serve the success metric must land in Non-goals.
- Writing vague acceptance criteria ("works well", "fast") that cannot become tasks.
- Mixing implementation detail into the proposed solution paragraph.
- Omitting owners/dates on open questions, which stalls the feature planner.
- Padding with extra sections that distract from the seven load-bearing ones.
