---
name: incident-response-protocol
description: Run a service incident response end-to-end when error rates spike, outages or degradation occur, from declaration through mitigation to blameless postmortem.
---

# Incident Response Protocol

## When to use
Use when a service incident is declared or suspected: error rate spikes, user-facing outage or degradation, latency regression, data loss, or any alert that may require on-call intervention. Applies to any production service or system regardless of stack.

## When not to use
- Do not use for routine debugging, code reviews, or pre-prod issues with no user impact.
- Do not use for a resolved transient blip that needs no ongoing coordination.
- Do not use to satisfy curiosity about a root cause after mitigation is complete — that belongs in the postmortem, not the active incident.

## Required inputs
- The affected service and observable symptom (error rate, latency, outage scope).
- Current alerting/on-call contacts or escalation path.
- Access to rollback, feature-flag, scaling, and load-shedding controls.
- A status/communication channel where users and stakeholders expect updates.

## Workflow
1. Declare the incident and assign severity (see Decision rules for classification).
2. Assign roles: Incident Commander drives mitigation; Comms Lead posts updates every 30 minutes; Scribe keeps the timeline of actions and observations.
3. Mitigate first, root-cause later: roll back the last deploy, disable the feature flag, scale out, or shed load. Understanding can wait; user pain cannot.
4. Communicate continuously using the template: impact, mitigation in progress, ETA, time of next update.
5. After mitigation holds, close the incident and run a blameless postmortem within 48 hours covering timeline, root cause, contributing factors, and action items with owners and dates.

## Decision rules
- If user-facing outage or degradation with no workaround → S1: page on-call immediately.
- If degraded but a workaround exists → S2: handle during business hours.
- If minor or internal-only impact → S3: normal channels, no page.
- If root cause is not immediately identifiable and mitigation is holding → close the incident and continue analysis inside the postmortem; never keep an incident open to satisfy curiosity while users are still hurt.
- If mitigation is not holding → escalate to the next on-call tier and consider broader rollback or traffic shedding.

## Output format
- A running incident timeline (kept by the Scribe) with timestamps for every detection, action, and communication.
- Status updates using: impact, mitigation in progress, ETA, time of next update.
- A postmortem document with: timeline, root cause, contributing factors, action items with owners and due dates.

## Validation
- Incident is considered handled when the observable symptom (error rate, latency, availability) returns to baseline and stays stable.
- Postmortem is complete when every action item has an owner and a date and the timeline has no unexplained gaps.
- Communication is adequate when no stakeholder reports being uninformed between updates.

## Pitfalls
- Jumping to root-cause analysis before mitigation — understand is secondary to user pain.
- Keeping an incident open past mitigation for curiosity or analysis.
- Skipping role assignment so nobody owns communication or the timeline.
- Postmortems that blame individuals — must stay blameless to keep reporting accurate.
- Missing severity assignment, which delays the correct escalation response.
