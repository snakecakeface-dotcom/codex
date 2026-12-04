---
id: reliability-overview
title: Reliability engineering overview
domain: Reliability
status: outline
blurb: RAM concepts — reliability, availability, maintainability.
tags:
- reliability
- overview
methodologies:
- reliability-methods
- risk-safety
requires:
- probability-statistics
citations:
- cite.civilmaterials.nasa_reliability
equations:
- eq.reliability.availability
- eq.reliability.mtbf
- eq.reliability.series_reliability
- eq.reliability.weibull_cdf
- eq.reliability.mttf_exponential
- eq.reliability.binomial_reliability_demo
- eq.reliability.bayesian_update_beta
---

# Reliability engineering overview

Reliability engineering asks whether a system performs its required function for a stated duration and environment. It combines design, testing, operational data, maintenance, and risk analysis to reduce failures and manage their consequences. Define the item, mission, operating conditions, and failure criteria before comparing reliability claims.

Reliability, availability, and maintainability are related but distinct. Reliability concerns failure-free operation over time; availability concerns readiness when needed and depends on both failures and restoration; maintainability concerns how effectively the system can be restored. A system with frequent faults may still have high availability if repairs are rapid, but that does not make it reliable.

## Lifecycle example

For a pump serving a critical process, engineers identify failure modes, estimate operating exposure, specify alarms and redundancy, and plan inspection and spare parts. Field records should distinguish operating hours, failures, repairs, and planned downtime. Those data can then inform redesign or maintenance intervals, with uncertainty and operating context preserved.

## Limits and links

Reliability estimates depend on definitions, data quality, changing conditions, and dependencies among components. A model cannot remove uncertainty or replace safety analysis. See [Failure distributions](topic.html?id=failure-distributions) and [Fault tree intro](topic.html?id=fault-tree-intro).
