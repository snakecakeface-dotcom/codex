---
id: nusselt-correlations
title: Nusselt-number correlations
domain: Chemical
status: outline
blurb: Use dimensionless correlations to estimate convection coefficients for a stated
  geometry and regime.
tags:
- heat
- dimensionless
methodologies:
- dimensional-analysis
- dimensionless-correlations
requires:
- convection-intro
- dimensional-analysis
equations:
- eq.heat.nusselt_definition
- eq.fluids.reynolds_number_pipe
- eq.heat.nusselt_number
- eq.heat.prandtl_number
- eq.heat.newton_cooling
- eq.heat.dittus_boelter
- eq.heat.grashof_number
- eq.heat.rayleigh_number
- eq.heat.stanton_number
- eq.heat.nusselt_flat_plate
citations:
- cite.mechchem-doe-heat-transfer
---

# Nusselt-number correlations

The Nusselt number compares convection at a surface with thermal conduction across a characteristic fluid length. Its definition [eq.heat.nusselt_definition] lets a correlation predict the heat-transfer coefficient \(h\) once fluid conductivity and the appropriate length are known. Correlations commonly depend on Reynolds and Prandtl numbers for forced flow, or Rayleigh and Prandtl numbers for natural convection.

## Correlation selection

Start with geometry and boundary conditions: internal pipe or external plate, constant wall temperature or heat flux, developing or fully developed flow, and laminar or turbulent regime. Select a correlation whose published range covers the Reynolds number, Prandtl number, length scale, and property-evaluation convention. Evaluate properties at a representative bulk or film temperature as specified by the correlation, then convert predicted Nusselt number to \(h\) using [eq.heat.nusselt_definition]. The DOE convection chapter describes why \(h\) varies with flow and fluid properties and is often established empirically.

## Checkable use

If a validated correlation gives \(Nu_D=100\) for water with conductivity 0.60 W/(m·K) in a 0.02 m tube, [eq.heat.nusselt_definition] gives \(h=3000\) W/(m²·K). That calculation only translates a correlation output; it does not establish that the selected correlation applies. Confirm that the tube is in the assumed regime and that the stated thermal entry conditions are met.

## Limits

Correlations are empirical or semi-empirical models, not universal laws. Geometry changes, surface roughness, buoyancy, property variation, entrance effects, and mixed convection can alter heat transfer. Correlations for single-phase forced convection do not predict boiling or condensation coefficients. Report the correlation and range with the estimate so another engineer can reproduce it. See [convection introduction](topic.html?id=convection-intro) for the physical meaning of \(h\), [continuum properties](topic.html?id=continuum-and-properties) for fluid data, and [heat exchangers](topic.html?id=heat-exchangers-lmtd) for combining film coefficients with wall resistance.

The property temperature can matter as much as the selected correlation when viscosity changes strongly with temperature. Some relations specify wall and bulk properties separately through a viscosity correction; applying such a correction outside its stated range can be less reliable than a simpler model. Keep the correlation's definitions and property conventions with the result.
