---
id: convection-intro
title: Introduction to convection
domain: Chemical
status: outline
blurb: Interpret convective heat transfer through a surface coefficient and fluid
  flow.
tags:
- heat
- convection
methodologies:
- continuum-fields
- transport-phenomena
requires:
- fourier-conduction
- reynolds-number
equations:
- eq.heat.convection_newton
- eq.heat.newton_cooling
- eq.heat.nusselt_number
- eq.heat.grashof_number
- eq.heat.rayleigh_number
- eq.heat.fourier_number_transient
- eq.heat.nusselt_flat_plate
citations:
- cite.mechchem-doe-heat-transfer
---

# Introduction to convection

Convection transfers heat between a surface and a moving or mixing fluid. Forced convection is driven by equipment or imposed flow; natural convection arises when buoyancy caused by density differences drives motion. In both cases the surface boundary layer controls transfer: fluid next to the wall responds to the wall temperature, while mixing and conduction carry energy between that layer and the bulk.

Engineers represent the net heat rate with Newton's cooling relation, [eq.heat.convection_newton](topic.html?id=convection-intro). The coefficient \(h\) is not a fixed material property like conductivity. It depends on geometry, flow regime, fluid properties, surface condition, and thermal boundary conditions. It is usually determined from experiment or an appropriate dimensionless correlation. The DOE handbook notes that turbulent flow often produces a higher coefficient than laminar flow because mixing thins the near-wall thermal layer.

## Example

Suppose a 0.20 m² surface at 80°C faces a well-mixed fluid at 30°C, and an applicable correlation or measurement gives \(h=50\ \mathrm{W/(m^2 K)}\). Applying [eq.heat.convection_newton] gives estimated heat loss 500 W from the surface to the fluid. This is a checkable estimate: reversing the temperature difference reverses the direction, and doubling area doubles heat rate if all else stays fixed.

## Limits

Choose a clear bulk temperature: for internal flow it is a cross-section energy average; for external flow it is often free-stream temperature; for boiling/condensation it is commonly saturation temperature. A single \(h\) presumes representative averaging and should not obscure spatially changing conditions. Radiation and conduction through walls may act simultaneously and must be added through a full resistance or energy balance rather than hidden inside an unexplained coefficient. See [Nusselt correlations](topic.html?id=nusselt-correlations), [heat exchangers](topic.html?id=heat-exchangers-lmtd), and [radiation](topic.html?id=radiation-intro).

Always identify whether the area is the surface actually exchanging heat and whether temperatures are local or averaged. A coefficient reported for one geometry cannot simply be carried to another: a plate in crossflow, a pipe interior, and a buoyancy-driven enclosure develop different boundary layers even when the same fluid is used.
