---
id: process-capability
title: Process capability
domain: Manufacturing
status: outline
blurb: Variation, Cp/Cpk intuition, and linking specs to process data.
tags:
- quality
- spc
methodologies:
- manufacturing-process
- reliability-methods
requires:
- manufacturing-overview
- probability-statistics
citations:
- cite.civilmaterials.nist_process_capability
equations:
- eq.mfg.process_capability_cpk
- eq.mfg.tolerance_stack_rss
- eq.mfg.scrap_rate
- eq.mfg.oee
- eq.mfg.cycle_time
- eq.mfg.cpk_def
- eq.automotive.ppm_def
- eq.mfg.spc_ucl
---

# Process capability

Process capability summarizes how a stable process’s output compares with engineering specification limits. It separates two questions: is the process centered, and is its spread small enough? Capability indices are estimates from process data, not guarantees that every item will conform.

## Interpreting indices

The potential capability index compares specification width with six estimated standard deviations. The centered index uses the nearer specification limit, so an off-center process receives a lower value. For example, for limits 9.5 to 10.5, a stable process centered at 10 with standard deviation 0.1 has potential capability about 1.67; if the mean shifts to 10.2, the centered index falls to 1.0 although spread is unchanged. This illustrates why location matters as well as variation.

Before calculating, check that data represent the process, measurement system is adequate, and time-ordered behavior shows stability. The common normal-model interpretation can mislead for skewed, mixed, autocorrelated, or drifting data. Capability is meaningful only relative to actual customer or engineering limits, not arbitrary control limits.

## Limits

Use control charts and process knowledge to investigate instability before reporting capability. Capability indices cannot establish causality or replace corrective action. Compare with [Manufacturing overview](topic.html?id=manufacturing-overview).
