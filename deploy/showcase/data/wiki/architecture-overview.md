# Architecture Overview

System context for all development and review work. Update this page when the topology changes.

## Services

The platform runs three cooperating services:

1. **Memory Core** (port 8420) - gateway for memory read/write, auth, skill and RAG data plane. All persistence is SQLite under /data.
2. **Memory Hub** (ports 8125 + 8424) - the Panel UI plus the Knowledge service. Panel proxies to Memory Core; Knowledge builds Wikis and CodeGraphs.
3. **Proxy** (port 8096) - API entry point for coding agents. Injects memory context and routes skills before forwarding to the upstream LLM.

## Key data flows

- Agent requests enter through the Proxy with a user_key; the Proxy verifies against Memory Core, injects team memory, then forwards upstream.
- Wiki ingest: raw markdown lands in the Knowledge service, an async LLM pipeline generates structured pages and a link graph. See [Engineering Onboarding](engineering-onboarding.md) for who reads what.
- CodeGraph sync: repository URLs are indexed into files/symbols/call edges; agents query impact paths before editing.

## Invariants

- Never call Memory Core from a browser directly; the Panel is the only supported UI path.
- Wiki and CodeGraph assets are asynchronous - always check status is `ready` before relying on them.
- All schema changes must be backwards compatible for one release cycle; see the [Deployment Runbook](deployment-runbook.md).
