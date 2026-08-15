---
name: agent-loadout-design
description: Design and tune an agent's asset loadout (skills, wiki pages, code graph, chat memory) by fixing recurring failures and evaluating each asset on a fixed eval set.
---

# Agent Loadout Design

## When to use
- An agent keeps missing relevant assets (e.g., wiki pages, skills) or underperforms its role.
- A user asks to improve an agent's configuration/loadout, or to decide which assets to add, keep, or remove.
- Evaluating whether a specific skill or asset is actually working for an agent.

## When not to use
- Not for authoring the content of a single skill — use skill-authoring guidance instead.
- Not for storing user preferences, project facts, or domain background — those belong in memory/wiki.
- Not for debugging a single one-off agent run.

## Required inputs
- The agent's recurring failures (observable symptoms, e.g., "misses relevant wiki pages").
- The inventory of available assets by type (skills, wiki pages, code graph entries, chat memory).
- A fixed set of 5 representative tasks covering the agent's expected work.
- (For evaluation) a way to score outcome quality and count turns per run.

## Workflow
1. Start from the agent's recurring failures, not from the list of available assets.
2. Add one asset at a time; after each addition, run the fixed 5-task eval set and compare outcomes before/after.
3. Pick the cheapest asset type that fixes the failure (see Decision rules).
4. Cap at 6 assets per agent. If a role needs more, split the role instead of stuffing the context.
5. Retire any asset that does not change outcomes on the eval set.

## Decision rules
- If the failure is a missing procedure or method, add a Skill.
- If the failure is missing reference facts, add a Wiki page.
- If the failure is about spatial facts of the codebase, add a CodeGraph entry.
- If the failure is evolving context that changes over time, use Chat Memory.
- If the agent already has 6 assets, split the role rather than adding more.
- If an asset moves neither outcome quality nor turn count, it is context noise — archive it.

## Output format
A loadout recommendation: for each agent, the assets to add/keep/remove, the specific failure each addresses, and the eval result supporting the decision.

## Validation
- Run the fixed 5-task eval set with and without each candidate asset (A/B test), scoring outcome quality and number of turns taken.
- An asset earns its place only if it improves at least one of the two metrics.
- Re-run the full eval set after assembling the final loadout to confirm no regression.

## Pitfalls
- Adding assets without first identifying a concrete recurring failure.
- Adding multiple assets at once — you cannot tell which one fixed the failure.
- Stuffing the context window: it is a shared team resource.
- Keeping assets that move no metric (context noise).
- Designing the loadout from what is available instead of what is failing.

## Supporting files
None.
