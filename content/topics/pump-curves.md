---
id: pump-curves
title: Pump curves & operating point
domain: Mechanical
status: outline
blurb: Determine delivered flow where a pump characteristic meets the system requirement.
tags:
- pumps
methodologies:
- dimensionless-correlations
- transport-phenomena
requires:
- darcy-weisbach
- minor-losses
citations:
- cite.mechchem-doe-pumps
- cite.mechchem-doe-head-loss
equations:
- eq.fluids.mass_flow
- eq.mechanical.pump_affinity
- eq.fluids.pump_power
- eq.fluids.pump_affinity_flow
- eq.mechanical.affinity_head
- eq.fluids.affinity_diameter
---

# Pump curves & operating point

A centrifugal pump curve relates delivered head to flow for a specified impeller and speed. The system curve represents the head required by the connected piping, elevation difference, pressure boundary conditions, and losses. Their intersection is the operating point: pump head supplied equals system head demanded. It is not generally the pump's maximum-flow rating or its best-efficiency point.

## Reading a system

For many turbulent pipe systems, frictional and fitting losses rise approximately with the square of flow, while static lift contributes a flow-independent offset. Thus the system curve can be steepened by added resistance, and the intersection shifts to lower flow and higher head. The DOE pump chapter explains this intersection method, and the DOE head-loss chapter describes straight-pipe and component contributions.

At fixed speed, closing a valve increases resistance and usually reduces flow; it does not change the pump's underlying speed-specific curve. Changing speed moves the pump curve according to [affinity laws](topic.html?id=affinity-laws), while the system remains governed by its own characteristics. A pump in parallel or series does not simply double the system delivery: the combined curve must still be intersected with system demand.

## Example and checks

If a pump curve indicates 20 m of head at 10 L/s and the system requires 20 m at that same flow, that point is consistent with operation. If the system requires 25 m there, the actual intersection will be at a different flow, often lower for a rising resistance curve. Read certified manufacturer curves at the actual speed and impeller diameter; account for liquid density when converting pressure rise to head and check efficiency, power, allowable operating region, and suction conditions.

## Limits

Catalog curves assume test conditions and may not represent viscous fluids, entrained gas, severe wear, or cavitating suction. The available net positive suction head must meet manufacturer requirements with margin; otherwise cavitation can damage the impeller and change performance. The operating point can be unstable or inefficient outside the preferred region. For component resistance see [minor losses](topic.html?id=minor-losses); for quantitative scale changes see [pump affinity laws](topic.html?id=affinity-laws).
