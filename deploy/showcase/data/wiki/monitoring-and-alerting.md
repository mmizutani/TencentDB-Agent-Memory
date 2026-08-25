# Monitoring and Alerting Guide

Owned by SRE. Companion to the Deployment Runbook page.

## Service SLOs

The Proxy targets 99.9 percent successful requests over 30 days, which gives an error budget of about 43 minutes of downtime. Memory Core targets the same 99.9 percent. The Panel UI targets 99.5 percent, about 3.6 hours.

## Alerting principles

Alert on symptoms users feel, such as error rate, latency, and availability, not on internal causes like CPU or garbage collection. Page only for what needs a human right now; everything else is a ticket. Every alert links to a runbook section that says what to do first. For burn rate: page at 14.4x budget burn over one hour, and ticket at 3x over 24 hours.

## Dashboards

Track the golden signals per service: latency at p50, p95, and p99, traffic, errors, and saturation. Put deploy markers on every chart so regressions are visually obvious. Show error budget remaining per service at the top.

## On-call

The rotation changes weekly on Monday at ten. Before handover, the outgoing on-call writes a shift summary into team chat memory: what broke, what was patched, and what to watch.
