# Showcase Seed — one-shot dataset for Memory Hub

Reproduces the `developer-01` demo team on any local TencentDB Agent Memory
instance **without clicking through the Panel UI**: 12 agents covering a full
software-delivery pipeline, 15 shared skills, an engineering-handbook wiki
(7 sources, LLM-ingested), two CodeGraphs, and all asset allocations.

```
Product Manager ─ Requirements Scout ─ Feature Planner ─ System Architect
      │                                        │
Implementation Builder ─ Code Reviewer ─ QA Engineer ─ Release Manager
      │                                              │
   SRE ──────────────── Agentic System Engineer ────┤
                                                Repo Caretaker
                                           Agent Harness Engineer
```

## Prerequisites

- The stack is running: `deploy/global-images/start-all.sh` (Panel on
  http://localhost:8125).
- The admin user_key exists at `deploy/global-images/.admin-key` (created on
  first boot), or export `TDAI_ADMIN_KEY`.

## Usage

```bash
cd deploy/showcase
python3 seed.py                    # full seed into team "developer-01"
python3 seed.py --dry-run          # report what would be created
python3 seed.py --skip-ingest \
               --skip-codegraph    # fast structural pass (no LLM / no clone)
python3 seed.py --team-name demo   # seed a second team instead
```

The script is **idempotent**: every step checks for an existing item by name
and skips it, so re-running after an interrupted seed is safe.

## What gets registered

| Item | Count | Notes |
|---|---|---|
| Team | 1 | `developer-01` |
| Agents | 12 | role prompt + rules prompt each (from `data/agents.json`) |
| Skills | 15 | full `SKILL.md` under `data/skills/`, owned per manifest, shared to team |
| Wiki | 1 | `team-docs-01`; 7 markdown sources in `data/wiki/`; ingest is async |
| CodeGraphs | 2 | TencentDB-Agent-Memory (`main`), nanoGPT (`master`); clone+index is async |
| Allocations | ~13 | wiki / codegraph → agent bindings per `data/seed-manifest.json` |

Instance-specific frontmatter fields in exported SKILL.md files (owner ids,
versions, timestamps) are stripped automatically before re-creation.

## Layout

```
deploy/showcase/
├── seed.py               # the seeder (Python 3 stdlib only)
├── README.md
└── data/
    ├── seed-manifest.json  # team/wiki/codegraphs/skills + allocation map
    ├── agents.json         # 12 agent definitions
    ├── skills/*.md         # 15 SKILL.md files
    ├── wiki/*.md           # 7 wiki source docs
    └── codegraphs.json     # 2 repos (informational; manifest is authoritative)
```

## Regenerating the data from a live instance

`data/` was exported from a seeded instance via the Panel API
(`/api/v1/meta/*`, `/api/v1/skill/*`, `/api/v1/knowledge/*`). To re-export
after evolving the dataset in the UI, list agents/skills/wiki per team, fetch
skills with `include_content: true`, and overwrite the files under `data/`.
