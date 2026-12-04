---
id: fault-tree-intro
title: Fault tree intro
domain: Reliability
status: outline
blurb: AND/OR logic for top events and cut-set thinking.
tags:
- fta
- logic
methodologies:
- reliability-methods
- risk-safety
requires:
- reliability-overview
- hazard-analysis-intro
citations:
- cite.civilmaterials.nasa_fault_tree
equations:
- eq.reliability.availability
- eq.reliability.series_reliability
- eq.reliability.parallel_reliability
- eq.reliability.mtbf
- eq.safety.event_probability_indep
- eq.reliability.k_out_of_n
---
# Fault tree intro

A fault tree is a top-down, deductive representation of how combinations of faults can produce a defined undesired event. Begin with a precise top event and operating context, then decompose it into immediate causes using logic gates. An OR gate means any listed input can cause its output; an AND gate means the listed inputs must occur together. Basic events may be component failures, human actions, or external conditions.

## Building and checking a tree

For a simple example, a system fails if either of two independent series pumps fails, so the top event is an OR of the two pump-failure events. If loss of backup power must occur alongside a primary equipment failure before system loss, that branch is an AND combination. The event definitions and gate meaning make this representation checkable; independence must not be assumed just because the branches are drawn separately.

Minimal cut sets are the smallest combinations of basic events sufficient to cause the top event. They help identify single points of vulnerability and combinations worth mitigating. Qualitative analysis can be valuable even when probabilities are unavailable; quantitative calculations need defensible event data and dependence modeling.

## Limits

A tree is only as complete as its boundary, assumptions, and analysts’ understanding. Dynamic sequences, common-cause failures, dependencies, and recovery actions may require explicit treatment. It is not proof that omitted scenarios cannot occur. See [Reliability engineering overview](topic.html?id=reliability-overview).
