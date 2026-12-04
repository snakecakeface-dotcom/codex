---
id: mass-balances
title: Mass balances
domain: Chemical
status: outline
blurb: Account for accumulation, inlets, outlets, generation, and consumption in process
  systems.
tags:
- balances
methodologies:
- conservation-laws
requires:
- algebra-essentials
- si-units
equations:
- eq.chemical.mass_balance
- eq.fluids.continuity
- eq.chem.mass_balance_open
- eq.chem.stoich_extent
- eq.chem.stoich_mass
concepts:
- concept.lumped_ode_balance
citations:
- cite.mechchem-doe-continuity
---

# Mass balances

A mass balance is conservation bookkeeping on a defined system boundary and component basis. For total mass, accumulation equals total inflow minus total outflow. For a reacting species, add production and consumption within the boundary; use [eq.chemical.mass_balance] with a clearly stated sign convention. At steady state, accumulation vanishes, but a reacting or separating process can still have different component flow rates at its inlets and outlets.

## A simple mixing example

Two brine feeds enter a steady mixer at 2 kg/s and 3 kg/s. With no evaporation, reaction, or leakage, total outlet flow is 5 kg/s. If the salt mass fractions are 0.05 and 0.10, salt inflow is 0.10 + 0.30 = 0.40 kg/s, so the well-mixed outlet salt fraction is 0.40/5 = 0.08. Total and component balances both close, and the answer lies between the feed concentrations.

## Solving process balances

Choose a basis, draw and label the process, then write balances for total mass and independent components. Use composition fractions consistently on a mass or molar basis; convert before combining unlike bases. For a nonreacting species, there is no generation or consumption term. For a reaction, stoichiometry constrains component generation rates; for a separator, component splits must be supplied or inferred from process information. A flow network's steady mass accounting is the same conservation principle as [continuity](topic.html?id=continuity-equation).

## Limits and cross-links

The balance does not determine unknown outlet splits unless enough independent relations are supplied. Recycle streams can create coupled equations, while transient tanks require inventory accumulation. Ensure all streams are included, and do not infer an unmeasured composition from total flow alone. Once rates and compositions are established, use [process energy balances](topic.html?id=energy-balances-process) for heat and work and [Fick diffusion](topic.html?id=fick-diffusion) for molecular species transport.


For reacting systems, a component balance is often written with reaction extent or stoichiometric production rates so that species equations remain mutually consistent. Independent balances are limited by elemental conservation: atoms are rearranged, not created. Reconcile measured flow and composition data against these constraints before using them for equipment sizing.
