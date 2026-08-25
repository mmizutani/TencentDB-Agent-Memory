# Architecture Decision Records

Index of ADRs maintained by the System Architect. The ADR Process skill describes how to write one.

## ADR-001: SQLite as the single state backend, July 2026

Status: accepted. Context: single-node deployment with a zero-ops requirement. Decision: SQLite with WAL mode for all persistent state. Consequences: no horizontal scaling, but no database to operate. Revisit if multi-node becomes a requirement.

## ADR-002: Bearer gate disabled by default for local deployments, August 2026

Status: accepted. Context: proxy auth does not send the gateway Bearer header yet, a known gap. Decision: keep the gateway API key empty in local deployments and document the risk. Consequences: anyone with port access gets system admin rights, which is acceptable on localhost only. Supersede when the proxy sends the header.

## ADR-003: Skills are extracted from conversations, not hand-written, August 2026

Status: accepted. Context: hand-written skills rot, while conversation-extracted skills encode what actually worked. Decision: skills enter the library through the extraction pipeline and get human review before sharing. Consequences: slower to add, but grounded in real usage.

## Writing a new ADR

Use the ADR Process skill: context, options with consequences, decision, and what becomes harder. One-way doors only. If reverting costs less than a sprint, skip the ADR and just try it.
