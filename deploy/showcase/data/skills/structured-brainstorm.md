---
name: structured-brainstorm
description: Run a structured team brainstorming session using diverge-cluster-converge-pre-mortem with RICE-lite scoring and forced-angle rotation to keep output fresh.
---

# Structured Brainstorm

## When to use
Use when facilitating or participating in a group idea-generation session that must produce ranked, actionable options — for example: what to build in a free engineering week, roadmap feature ideas for a user segment, or process-improvement ideas for a team. The method works whenever you need many candidate ideas, clustered into themes, scored, and pressure-tested before presenting.

## When not to use
- Do not use for quick individual ideation where one good answer suffices — the full four-phase ceremony is overkill.
- Do not use for formal decision-making on an already-narrowed list (that is prioritisation, not brainstorming).
- Do not use to record project facts, user preferences, or one-off session outcomes — those belong in memory/wiki, not a skill workflow.

## Required inputs
- A session topic or constraint (e.g. "ideas for power users", "features for the next quarter").
- Optional: a fixed timebox per phase (e.g. 10 minutes diverge).
- Optional: a log of previously rejected ideas with their rejection reasons (needed for the circulation step).
- Optional: participants. The method works solo, but divergence is richer with a group.

## Workflow
1. Phase 1 — Diverge: generate 10+ ideas in one line each, no filtering or critique. Spread ideas across four categories: workflow automation, insight surfacing, integrations, reliability. Apply the forced angle for this session (see Decision rules) throughout generation.
2. Phase 2 — Cluster: group the raw ideas into at most 3 themes and give each theme a name that captures its intent.
3. Phase 3 — Converge: score each theme with RICE-lite (reach, impact, confidence, effort — each 1–5 or similar scale) and pick the top two themes.
4. Phase 4 — Pre-mortem: for each of the top two picks, list the top three ways it could fail.
5. Present output in the format below.

## Decision rules
- Forced angle rotation (prevents same-ideas-every-time): alternate a different distortion across sessions:
  - Constraints — "what if budget were 10x / 0.1x?"
  - Inversions — "what would make users leave?"
  - Adjacencies — "what do adjacent teams build?"
- Rejected-idea circulation: every session, replay each previously rejected idea once together with the reason it was rejected — rejections age and ideas circulate back into the pool.
- If a session produced fewer than 10 distinct ideas, run a second diverge pass with a different forced angle before clustering.
- If clustering yields more than 3 themes, merge the weakest themes or drop the outliers; never converge on more than 3.
- If two themes tie on RICE-lite score, break the tie with effort (prefer the cheaper) and record the reason.

## Output format
Per session, report the top two themes (and optionally the full ranked list), each as:
- Theme name
- One-line pitch
- RICE-lite score (breakdown optional)
- Top three pre-mortem failure modes

## Validation
- Diverge phase contained no filtering: all raw ideas are present before clustering.
- At most 3 themes emerged from clustering.
- Top two themes each carry a pre-mortem with exactly three failure modes.
- A forced angle is explicitly named in the session (and differs from the previous session's angle, if known).
- Previously rejected ideas were replayed with their rejection reasons, if a log existed.

## Pitfalls
- Filtering or critiquing during diverge — kills volume and psychological safety; defer all judgement to the converge phase.
- Converging on more than 3 themes — dilutes focus and makes scoring noisy.
- Skipping the pre-mortem — picks look good on paper but fail in predictable ways that were never surfaced.
- Reusing the same forced angle every session — re-produces the same idea set; the angle must rotate.
- Scoring themes before they are named and understood — score after clustering, never on raw idea lists.
- Recording only the winning ideas and losing the rejected log — the rejected log is the fuel for future sessions' circulation step.
