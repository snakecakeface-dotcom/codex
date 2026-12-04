---
id: minor-losses
title: Minor losses
domain: Mechanical
status: outline
blurb: Estimate additional pressure or head loss through fittings, valves, and area
  changes.
tags:
- fluids
methodologies:
- dimensionless-correlations
requires:
- darcy-weisbach
equations:
- eq.fluids.minor_loss
- eq.fluids.darcy_weisbach_pressure
- eq.fluids.minor_loss_k
- eq.fluids.orifice_flow
citations:
- cite.mechchem-doe-head-loss
---

# Minor losses

Fittings, entrances, exits, bends, tees, and valves dissipate mechanical energy as a flowing fluid changes direction, area, or momentum. Their loss is often called “minor,” but a dense arrangement of fittings or a partly closed valve can dominate straight-pipe friction. Engineers commonly represent a component by a loss coefficient \(K\), referenced to a specified mean velocity; the head-loss relation is [eq.fluids.minor_loss].

## Example and accounting

Suppose a fitting has \(K=2.0\) based on pipe velocity 3 m/s. With gravity 9.81 m/s², its estimated head loss is about 0.92 m of fluid. In a line with several components, sum each component's loss using the correct reference velocity and combine with straight-pipe friction from [Darcy–Weisbach](topic.html?id=darcy-weisbach). Do not add a tabulated equivalent pipe length and its corresponding K loss for the same fitting; that counts the same dissipation twice.

Loss coefficients depend on fitting geometry, size, flow regime, valve opening, and sometimes Reynolds number. A coefficient for a fully open valve cannot safely represent a throttled valve. Junctions may have different coefficients for each branch and flow direction. The DOE handbook emphasizes that the term “minor” can be misleading and discusses both K-based and equivalent-length methods.

## Limits

The quadratic velocity form is most useful for incompressible turbulent flows and a coefficient measured or correlated for the relevant conditions. Compressible, two-phase, strongly transient, or cavitating flow may need dedicated models. Upstream disturbances and interaction between nearby fittings can make simple independent-K summation inaccurate. Include elevation and pressure requirements in the system energy balance, then find a pump operating point from the combined system curve; see [pump curves](topic.html?id=pump-curves) and [friction factor](topic.html?id=friction-factor).

When using published coefficients, note whether the reference speed is based on upstream pipe area, downstream area, or the fitting throat. A coefficient copied without this convention may produce a large error even if the fitting name matches. Preserve the source and conditions for each K value in a design calculation.
