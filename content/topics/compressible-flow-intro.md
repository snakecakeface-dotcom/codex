---
id: compressible-flow-intro
title: Introduction to compressible flow
domain: Mechanical
status: outline
blurb: Mach number, total states, and choking organize gas-flow analysis.
tags:
- compressible
- Mach
methodologies:
- continuum-fields
- transport-phenomena
requires:
- ideal-gas
- continuity-equation
- reynolds-number
equations:
- eq.fluids.continuity
- eq.thermo.ideal_gas
- eq.fluids.mach_number
- eq.fluids.mach_number_def
- eq.thermo.speed_of_sound_ideal
- eq.fluids.isothermal_compressibility_factor
- eq.fluids.euler_eq_along
- eq.fluids.mach_angle
- eq.thermo.isentropic_relation
citations:
- cite.mechchem-nasa-mass-flow
---

# Introduction to compressible flow

Compressible-flow analysis matters when density changes appreciably along a gas stream. The Mach number, defined in [eq.fluids.mach_number], compares local flow speed with the local speed of sound; it helps identify when pressure disturbances and density changes strongly affect the solution. Low-Mach gas flows may often be approximated as constant-density, but that is an approximation to test against the pressure and temperature range, not a universal rule.

## Nozzles and choking

Mass conservation requires the same mass flow through each section of a steady, leak-free duct, using the density at that section. In a converging nozzle, increasing the downstream demand can increase flow until the throat reaches sonic conditions. Once choked, a further decrease in downstream pressure does not increase the mass flow for fixed throat area and upstream stagnation state under the ideal, isentropic model. The NASA Glenn mass-flow treatment derives this limit and explains why the throat controls the mass flow.

For a converging-diverging nozzle, subsonic gas accelerates in the converging part; after choking, the diverging part can accelerate the gas supersonically. Shocks, friction, heat addition, and changing back pressure alter this simple picture. A nozzle calculation therefore begins by specifying whether the flow is treated as ideal and isentropic and whether the exit can adapt to ambient pressure.

## A checkable estimate

Air at ordinary conditions has a sound speed near 340 m/s. A measured speed of 34 m/s gives Mach about 0.10, usually a regime where density variation is modest for small pressure changes. A speed of 340 m/s gives Mach about one, where compressibility must be modeled. In either case, use absolute pressure and temperature with the ideal-gas property model only when it is suitable; consult [ideal-gas model](topic.html?id=ideal-gas) and [continuity](topic.html?id=continuity-equation).

## Limits

Mach number alone does not specify a complete flow field. Boundary layers, area changes, losses, heat transfer, gas composition, and real-gas behavior may matter. Isentropic relations assume reversible adiabatic flow and should not be applied across shocks or strongly dissipative devices. For property variation and transport assumptions, see [continuum hypothesis & fluid properties](topic.html?id=continuum-and-properties).
