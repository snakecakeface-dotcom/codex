---
id: friction-factor
title: Pipe friction factor
domain: Mechanical
status: outline
blurb: Select Darcy friction factor from Reynolds number and relative roughness.
tags:
- fluids
- friction
methodologies:
- dimensionless-correlations
requires:
- darcy-weisbach
- numerical-methods
equations:
- eq.fluids.laminar_friction
- eq.fluids.reynolds_number_pipe
- eq.fluids.darcy_weisbach_pressure
- eq.fluids.colebrook_idea
citations:
- cite.mechchem-doe-head-loss
- cite.mechchem-doe-flow-regimes
---

# Pipe friction factor

The Darcy friction factor \(f_D\) is a dimensionless multiplier for frictional loss in straight-pipe flow. It is not the same as the Fanning friction factor; the Darcy value is four times the Fanning value under their usual definitions. In laminar, fully developed flow in a circular tube, use [eq.fluids.laminar_friction]. In turbulent flow, friction depends on Reynolds number and relative roughness, so charts or explicit correlations are used. The resulting factor enters the Darcy–Weisbach relation [eq.fluids.darcy_weisbach_pressure].

## Selecting a method

First calculate Reynolds number using fluid properties at a representative bulk condition and form relative roughness as absolute roughness divided by pipe diameter. Laminar flow permits the simple inverse-Reynolds relation. Turbulent flow requires a correlation such as Colebrook's implicit relation or a validated explicit approximation; the Colebrook equation may be solved iteratively. The DOE handbook describes obtaining the turbulent value from the Moody chart using Reynolds number and relative roughness.

As a check, for a smooth circular pipe at \(Re_D=1000\), [eq.fluids.laminar_friction] gives a Darcy factor of 0.064. At \(Re_D=40{,}000\), flow is generally turbulent in ordinary pipe conditions and roughness can materially change the result, so the laminar relation should not be extrapolated.

## Limits and cautions

The fully developed circular-pipe formulas do not automatically apply to entrance regions, non-circular ducts, strongly unsteady flow, or transitional conditions. Use hydraulic diameter for many non-circular ducts only with an appropriate correlation. Friction factor definitions and velocity conventions must match the equation used. Distinguish straight-pipe friction from fittings and valves, whose additional losses are covered in [minor losses](topic.html?id=minor-losses); both contribute to a system curve and pump operating point in [pump curves](topic.html?id=pump-curves).

The transition interval deserves special care: its flow may switch between states, so a single friction factor can be less predictable than either a clearly laminar or fully turbulent value. When sizing a system near transition, evaluate the sensitivity of required head to plausible friction-factor choices rather than reporting unjustified precision.
