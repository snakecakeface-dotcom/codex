---
id: effectiveness-ntu
title: Effectiveness–NTU method
domain: Chemical
status: outline
blurb: Predict heat-exchanger duty from capacity rates and conductance without known
  outlet temperatures.
tags:
- HX
methodologies:
- transport-phenomena
requires:
- heat-exchangers-lmtd
- energy-balances-process
equations:
- eq.heat.ntu
- eq.heat.effectiveness
- eq.heat.overall_u
- eq.heat.ntu_effectiveness_counter
citations:
- cite.mechchem-buet-ntu
- cite.mechchem-doe-exchangers
---

# Effectiveness–NTU method

The effectiveness–number-of-transfer-units method is useful when exchanger outlet temperatures are not known, so the log-mean temperature-difference method cannot directly size the area. Calculate stream heat-capacity rates and the dimensionless transfer units using [eq.heat.ntu]. Effectiveness is actual heat transfer divided by the maximum thermodynamically possible transfer for the inlet temperatures, as defined by [eq.heat.effectiveness].

The number of transfer units is based on conductance divided by the smaller heat-capacity rate, and capacity-rate ratio compares the two streams. The relation between effectiveness, NTU, capacity ratio, and flow arrangement is selected from the appropriate model or chart; there is no single arrangement-independent curve. Parallel-flow and counterflow arrangements have different behavior, and shell-and-tube or crossflow exchangers require their own relations.

## Checkable example

Hot and cold streams enter at 100°C and 20°C. Let \(C_{min}=1.0\) kW/K and suppose a suitable exchanger model gives effectiveness 0.60. Then maximum possible duty is 1.0 × (100−20)=80 kW, so actual duty is 48 kW. If the hot stream has \(C_h=2.0\) kW/K, its idealized temperature drop is 48/2 = 24 K; if the cold stream is \(C_c=1.0\) kW/K, its rise is 48 K. Those implied outlet values should satisfy the chosen flow arrangement and energy balance.

## Limits and cross-links

The method presumes steady operation and a defined heat-capacity model; phase change, variable properties, heat loss, fouling, or maldistribution may require modified analysis. Always check the resulting temperatures against physical feasibility and the exchanger's flow arrangement. The DOE heat-exchanger chapter explains that counterflow often transfers more heat than parallel flow under comparable conditions. For known terminal temperatures, use [LMTD](topic.html?id=heat-exchangers-lmtd); for component balances, see [process energy balances](topic.html?id=energy-balances-process).

Effectiveness is bounded by the available inlet-temperature driving force, so a calculated value above one signals an inconsistent duty, sign, or capacity-rate basis. After estimating duty, recover each outlet temperature from its own stream energy balance and verify that neither exceeds the physically allowed limiting temperatures for the selected arrangement.
