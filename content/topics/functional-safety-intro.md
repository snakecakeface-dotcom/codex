---
id: functional-safety-intro
title: Functional safety intro
domain: Safety
status: outline
blurb: Safety-related control functions detect dangerous conditions and act to achieve
  or maintain a safe state.
tags:
- sil
- sis
methodologies:
- risk-safety
- feedback-control
requires:
- hazard-analysis-intro
- control-systems-overview
citations:
- cite.functional-safety-iec
equations:
- eq.safety.sil_pfd
- eq.safety.lopa_risk_reduction
- eq.safety.hazard_rate_event
- eq.reliability.parallel_reliability
- eq.safety.sil_risk_graph_idea
- eq.safety.sil_pfd_target
- eq.safety.sil_risk_reduction_order
---

# Functional safety and safety instrumented functions

Functional safety concerns the part of overall safety that depends on a system correctly sensing a hazardous condition and taking a defined action. In a process plant, a safety instrumented function (SIF) may detect high pressure and close a feed valve or initiate a trip. The sensors, logic solver, final elements, utilities, and their interfaces form a safety instrumented system (SIS). A process control loop may regulate normal operation, but it should not automatically be credited as an independent protective layer.

## Risk reduction and SIL

Safety integrity level (SIL) expresses a specified level of integrity for a safety function within a defined sector standard and operating mode. It is not a generic quality label for a whole plant, nor does selecting a SIL by itself establish that risk is tolerable. First analyze hazards and consequences, define a tolerable-risk basis, identify independent protection layers, and determine whether a SIF is needed and what risk reduction it must provide. See [hazard analysis](topic.html?id=hazard-analysis-intro) and [process safety](topic.html?id=process-safety-petro).

For each SIF, define the initiating condition, safe action, response time, operating mode, and boundary. Then specify, design, verify, validate, commission, proof-test, maintain, and manage changes across the lifecycle. Common-cause failures, bypasses, proof-test coverage, diagnostics, demand frequency, and failures of valves or sensors all affect achieved integrity. A numerical reliability target is meaningful only with its assumptions, architecture, failure data, and proof-test regime.

## Limits

Functional safety is one risk-control technique, not a replacement for inherently safer design, mechanical protection, competent operation, or emergency planning. Standards and SIL interpretation are sector-specific; consult the applicable current edition and qualified functional-safety practitioners for real projects. This conceptual introduction does not assign a SIL or certify a design.

**Related topics:** [Engineering safety](topic.html?id=engineering-safety-overview), [Control systems](topic.html?id=control-systems-overview).
