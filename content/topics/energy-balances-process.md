---
id: energy-balances-process
title: Process energy balances
domain: Chemical
status: outline
blurb: Structure steady and transient energy accounting for process equipment.
tags:
- balances
- thermo
methodologies:
- conservation-laws
requires:
- mass-balances
- first-law-thermo
equations:
- eq.thermo.steady_energy_balance
- eq.thermo.steady_flow_energy
- eq.thermo.enthalpy_def
- eq.energy.carnot
concepts:
- concept.lumped_ode_balance
citations:
- cite.mechchem-doe-energy
- cite.mechchem-doe-exchangers
---

# Process energy balances

An energy balance follows a defined process unit or control volume. Start by drawing its boundary, identifying all inlet and outlet streams, heat transfer, shaft or electrical work, and energy accumulation. For a steady unit, accumulation is zero; for an unsteady batch or filling operation it is not. Stream enthalpy conveniently includes internal energy and flow work, while kinetic and potential energy changes may be negligible only after checking speeds and elevations.

For an ordinary steady process with negligible kinetic and potential energy changes and no shaft work, heat into the unit equals the difference between outlet and inlet enthalpy flow, as expressed in [eq.thermo.steady_energy_balance] with the relevant terms retained or neglected as justified. In a single-phase liquid with nearly constant heat capacity, use the heat-capacity model to estimate sensible heating; when phase change occurs, use enthalpy data. Reaction heat must be handled consistently through formation enthalpies or an explicit heat-of-reaction term, not counted twice.

## Worked mixing check

Mix two liquid feeds of the same substance with equal mass-flow rates and equal constant heat capacity, one at 20°C and one at 60°C, in an insulated steady mixer. With no work or phase change, the outlet enthalpy flow is the sum of the inlets; equal capacity rates give a mixed outlet temperature of 40°C. If the feeds differ in composition or heat capacity, use total enthalpy balance rather than averaging temperatures.

## Reliable bookkeeping

Keep mass and energy balances on compatible bases and units. First solve for flow rates and composition using [mass balances](topic.html?id=mass-balances); then use property data consistent with phase and pressure. Heat-exchanger streams, for example, should yield matching hot-side and cold-side duties if external losses are negligible. The [first law](topic.html?id=first-law-thermo) supplies the physical accounting principle, while [steam tables](topic.html?id=steam-tables) provide real-water properties. This page's entropy relation is not a substitute for energy conservation; consult [second-law thermodynamics](topic.html?id=second-law-thermo) when testing feasibility and irreversibility.
