# Product Glossary and Roadmap Process

Owned by Product Manager. Shared vocabulary keeps specs and reviews unambiguous.

## Core terms

- **Memory Asset** - any reusable unit in the Hub: Skill, Wiki, CodeGraph, Chat Memory.
- **Loadout** - the set of assets bound to one agent. See the Agent Team Playbook.
- **Space / Instance** - the isolation unit behind the service id in proxy URLs (e.g. /claude-code/**default**).
- **Extraction** - turning a raw conversation into a structured Skill via the LLM pipeline.
- **Ingest** - turning raw markdown into structured Wiki pages and a link graph.

## Roadmap process

1. Intake: problems arrive as tickets; PM clusters them into themes monthly.
2. Prioritization: RICE scoring (Reach, Impact, Confidence, Effort), reviewed with the team.
3. Commitment: quarterly themes, monthly checkpoints; slack reserved for S1 fixes.
4. Acceptance: features ship only against PRD acceptance criteria written up front.

## Non-goals discipline

Every PRD carries a Non-goals section; suggestions that fail the success metric go there with a reason. Scope creep is a planning failure, not a coding achievement.
