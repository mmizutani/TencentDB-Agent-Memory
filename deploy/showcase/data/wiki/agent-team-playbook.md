# Agent Team Playbook

How we run the agent team. Owned by the Agentic System Engineer.

## Current roster (10 agents)

| Role | Loadout focus |
|---|---|
| Product Manager | wiki, PRD skill |
| Requirements Scout | wiki, research skill |
| Feature Planner | wiki |
| System Architect | codegraph, wiki, ADR skill |
| Implementation Builder | codegraph, wiki, coding skill |
| Code Reviewer | codegraph, review skill |
| QA Engineer | triage skill |
| Release Manager | wiki, release skill |
| SRE | wiki, incident skill |
| Agentic System Engineer | codegraph, wiki, loadout skill |

## Principles

1. Smallest loadout that works - context noise costs accuracy (cap: 6 assets).
2. Skills for procedures, Wiki for reference facts, CodeGraph for code topology, Chat Memory for evolving context. Pick the cheapest type that fixes the failure.
3. Skills enter via conversation extraction, get reviewed, then shared. See [ADR-003](adr-index.md).
4. Quarterly retirement: assets nobody queried get archived.

## Evaluating changes

Fixed eval set of 5 tasks per agent; A/B with/without the changed asset; score outcome quality and turns taken. Details in the Agent Loadout Design skill and [Product Glossary](product-glossary.md).
