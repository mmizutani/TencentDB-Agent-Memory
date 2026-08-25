---
name: subagent-orchestration
description: Decide when and how to decompose a task into parallel subagents, validate their outputs, and merge results into a single deliverable.
---

# Subagent Orchestration

## When to use
Use when a task spans multiple stages (e.g. research + coding + review) and you must decide whether to execute alone or spawn subagents. Recurring trigger questions: "Should I do this alone or spawn subagents?", "How do I parallelize this?", "How do I validate subagent outputs?"

## When not to use
- Small, single-context tasks where decomposition overhead exceeds the parallelism benefit.
- Coupled creative work that needs shared, evolving context — keep it in a single agent context.
- Any memory/wiki/code-graph or user-preference content; this is an execution method, not knowledge storage.

## Required inputs
- A task description with distinguishable stages.
- A judgment of which stages are independent (no shared working memory needed) vs coupled.
- An expected output schema/interface for each subagent (format, sections, budget).

## Workflow
1. Decompose the task into stages; mark each stage independent or coupled.
2. Route independent, context-heavy stages to parallel subagents; keep coupled creative work in a single agent context.
3. Define the interface between agents up front: input contract, output schema (e.g. a research brief format), and token budget per subagent.
4. The orchestrator only routes and validates outputs — it never does the stage work itself.
5. Enforce caps: max 3 concurrent subagents, max 2 levels deep.
6. Run a final merge step: one agent consolidates all subagent outputs into the deliverable.

## Decision rules
- If a stage is independent and context-heavy, spawn a parallel subagent for it.
- If a stage is coupled (needs shared evolving context), keep it in the orchestrator/single agent context.
- If a subagent output fails validation, send it back once with the specific gap named.
- If a stage fails twice, absorb it: the orchestrator performs that stage's work itself.
- If no subagent is needed, do the work directly.

## Output format
The deliverable produced by the final merge step. Every subagent output must match its declared schema; the merged deliverable must integrate all validated outputs coherently.

## Validation
- Mechanically verify each subagent output against its declared schema and a checklist the orchestrator can check without domain judgment: all sections present, sources cited, budget respected.

## Pitfalls
- Going deeper than 2 levels loses more at the interfaces than parallelism gains.
- Running more than 3 concurrent subagents degrades coordination.
- The orchestrator doing stage work defeats the purpose of parallelization.
- Endless retries: cap at one retry per failing stage, then absorb it into the orchestrator.
- Skipping the interface definition causes mismatched outputs that fail merge.

## Supporting files
None.
