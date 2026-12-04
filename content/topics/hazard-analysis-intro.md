---
id: hazard-analysis-intro
title: Hazard analysis intro
domain: Safety
status: outline
blurb: Structured methods help teams identify hazardous scenarios, causes, consequences,
  and safeguards.
tags:
- hazop
- fmea
methodologies:
- risk-safety
requires:
- engineering-safety-overview
citations:
- cite.hazard-analysis-osha
equations:
- eq.safety.risk
- eq.safety.risk_matrix
- eq.safety.lopa_risk_reduction
- eq.safety.event_tree_freq
- eq.safety.risk_priority_number
- eq.safety.far_field_overpressure_idea
- eq.safety.hazop_risk_score
- eq.safety.bowtie_barrier_fail
---

# Hazard analysis: make failure scenarios discussable

Hazard analysis is a structured search for conditions that can cause harm, followed by evaluation of causes, consequences, and controls. It is not a prediction that every listed event will occur, nor a substitute for design decisions. Choose the method to fit the question, system definition, lifecycle stage, and available information; document boundaries, assumptions, participants, and follow-up actions.

## HAZOP and FMEA answer different questions

A hazard and operability study (HAZOP) examines a defined process or system in manageable sections. The team applies guide words such as “no,” “more,” or “reverse” to a design intent parameter—flow, pressure, temperature, composition—and asks what deviation could arise, why, what follows, and what safeguards exist. For a feed line with intended forward flow, “no flow” might prompt causes such as a closed valve or blockage and consequences such as loss of cooling downstream. Record recommendations with an accountable owner and due date; do not let brainstorming end as an untracked list.

Failure mode and effects analysis (FMEA) starts from components or functions and asks how each can fail, what the local and system effects are, how failure is detected, and what action reduces risk. A pump failure mode might be “fails to deliver flow”; the team then evaluates the consequences in its actual context. A numerical priority score can help sort discussion but should not conceal severity, uncertainty, or interactions among failures.

## Make the analysis useful

Use current drawings, requirements, operating procedures, and incident information; include knowledgeable operators and maintainers as well as designers. Revisit analyses after design changes, incidents, or new operating experience. Track safeguards to their owners and verify completion in the design or field. Link [engineering safety](topic.html?id=engineering-safety-overview) for the hierarchy of controls and [functional safety](topic.html?id=functional-safety-intro) when a safety-related control function is being considered.

Analysis quality depends on scope and expertise. A generic worksheet cannot certify completeness, and qualitative categories are not quantitative risk estimates.

**Related topics:** [Engineering safety](topic.html?id=engineering-safety-overview), [Process safety](topic.html?id=process-safety-petro).
