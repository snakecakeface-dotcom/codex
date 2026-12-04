---
id: heat-exchangers-lmtd
title: Heat exchangers — LMTD
domain: Chemical
status: outline
blurb: Size or rate an exchanger using overall conductance and terminal temperature
  differences.
tags:
- HX
methodologies:
- transport-phenomena
requires:
- convection-intro
- energy-balances-process
equations:
- eq.heat.exchanger_duty
- eq.heat.lmtd
- eq.heat.convection_newton
- eq.heat.lmtd_def
- eq.heat.overall_u
- eq.heat.parallel_flow_lmtd_sign
citations:
- cite.mechchem-doe-exchangers
---

# Heat exchangers — LMTD

A heat exchanger transfers energy between streams that are usually separated by a wall. For steady operation with negligible external heat loss, the hot-side energy decrease should match the cold-side increase. The log-mean temperature difference (LMTD) condenses the changing local temperature driving force along the exchanger into one effective mean; its definition is [eq.heat.lmtd]. The heat-duty relation using overall conductance is [eq.heat.exchanger_duty].

## Terminal differences and example

For a counterflow exchanger, pair the hot inlet with the cold outlet at one end, and the hot outlet with cold inlet at the other. Suppose the hot stream cools from 150°C to 90°C while the cold stream warms from 30°C to 70°C. The terminal differences are 80 K and 60 K; evaluating [eq.heat.lmtd] gives about 69.5 K. Using an arithmetic mean would be close here, but can be inaccurate when end differences differ greatly.

In practice, multi-pass and crossflow exchangers may need a correction factor or a configuration-specific method. If outlet temperatures are unknown, it may be more direct to use the [effectiveness–NTU method](topic.html?id=effectiveness-ntu). The DOE exchanger chapter describes parallel and counterflow arrangements and notes that counterflow can sustain a more uniform temperature difference under comparable conditions.

## Assumptions and checks

LMTD analysis assumes steady operation, approximately constant heat-capacity rates and overall coefficient, and correctly assigned terminal differences. If one stream changes phase, its temperature may stay near saturation while latent heat is transferred; its enthalpy balance still matters. Never take the logarithm of a negative or zero terminal difference: a temperature cross or pinch can indicate an infeasible specification or a changed flow arrangement. Check energy balance, units of area and \(U\), and fouling assumptions. See [convection](topic.html?id=convection-intro) for film coefficients and [process energy balances](topic.html?id=energy-balances-process) for stream duty.

A useful design check is to compare calculated duty with both stream-side enthalpy changes, then inspect the minimum local temperature approach for pinch constraints. If fouling or manufacturing tolerances are important, use a conservative overall coefficient or explicit fouling resistance and report the area basis used.
