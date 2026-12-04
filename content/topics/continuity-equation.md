---
id: continuity-equation
title: Continuity equation
domain: Mechanical
status: outline
blurb: Apply conservation of mass to ducts, junctions, and control volumes.
tags:
- fluids
- conservation
methodologies:
- conservation-laws
requires:
- continuum-and-properties
- derivatives
equations:
- eq.fluids.continuity
- eq.fluids.mass_flow
- eq.math.divergence
- eq.fluids.continuity_incomp
- eq.fluids.euler_eq_along
citations:
- cite.mechchem-doe-continuity
---

# Continuity equation

Continuity is conservation of mass written for a chosen control volume. At steady state, total mass inflow equals total mass outflow; when density varies, volumetric flow rate need not be the same at every port. For a single uniform duct section, mass flow is density times area times cross-section-average normal velocity. The multiport steady relation is [eq.fluids.continuity]. Its density factor is essential for gases and for any system where temperature or pressure changes.

## Worked duct check

Water flows steadily through a pipe that narrows from 0.10 m² to 0.05 m². If density is effectively constant and the mean inlet speed is 2 m/s, the outlet speed must be 4 m/s: halving the area doubles velocity so the same mass crosses both sections each second. If the fluid is a gas and the density also changes, the outlet speed instead follows from preserving the product of density, area, and velocity; area alone is insufficient.

For a control volume with accumulation, use the general statement: accumulation equals mass entering minus mass leaving, with source or reaction terms added for a species balance. [Mass balances](topic.html?id=mass-balances) extends this accounting to process units; [compressible flow](topic.html?id=compressible-flow-intro) applies it where gas density varies.

## Assumptions and use

The one-dimensional port form uses average normal velocity and is exact as a port-integrated statement when density and velocity profiles are appropriately averaged. A simple area-times-mean-velocity model assumes a usable cross-sectional mean. Steady state means local stored mass is not changing; it does not mean velocity is zero. For an incompressible liquid of constant density in a single inlet/outlet path, mass conservation reduces to equal volumetric flow rates. Leaks, multiple branches, phase change, and transient filling require all streams and accumulation to be included explicitly.

The DOE Fundamentals Handbook presents the control-volume interpretation and distinguishes mass flow from volumetric flow. For pressure changes without motion, see [hydrostatics](topic.html?id=hydrostatics); for flowing-fluid energy, see [first law](topic.html?id=first-law-thermo).
