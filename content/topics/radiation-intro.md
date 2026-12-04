---
id: radiation-intro
title: Thermal radiation basics
domain: Chemical
status: outline
blurb: Estimate thermal radiation exchange using absolute temperatures, emissivity,
  and geometry.
tags:
- heat
- radiation
methodologies:
- continuum-fields
- transport-phenomena
requires:
- si-units
- algebra-essentials
equations:
- eq.heat.radiation_exchange
- eq.heat.stefan_boltzmann
- eq.heat.gray_body
- eq.heat.view_factor_reciprocity
- eq.heat.schwarzschild_radiosity_idea
citations:
- cite.mechchem-doe-radiation
---

# Thermal radiation basics

Thermal radiation is energy transfer by electromagnetic waves emitted because matter has temperature. Unlike conduction and convection, radiation does not require a material medium, so exchange can occur across a vacuum. A blackbody is an ideal emitter and absorber; a real surface emits less, represented in simple models by emissivity. Net exchange depends not only on temperature but also on surface properties, orientation, and what each surface can “see.”

For two gray surfaces, an effective emissivity and view factor encode material and geometry effects in [eq.heat.radiation_exchange]. Temperatures in a fourth-power relation must be absolute. The Stefan–Boltzmann constant is fixed; emissivity and view factor are dimensionless. For an enclosure with multiple surfaces, radiosity or a radiation-resistance network is typically needed rather than treating each surface as an isolated blackbody.

## Order-of-magnitude check

Radiative heat transfer grows rapidly with temperature because it depends on the difference of fourth powers. If two large black surfaces exchange heat with a clear view, a hot surface at 800 K facing a 300 K environment has a positive net radiative transfer from hot to cold. A lower-temperature difference cannot be compared using Celsius values in the fourth-power expression; always convert to kelvin first and include the geometry and emissivity model.

## Assumptions and limits

Gray-surface models treat emissivity as independent of wavelength and direction over the range of interest. Real surfaces may be spectrally selective, oxidized, rough, or partly reflecting; windows and participating gases can absorb and emit. A view factor must satisfy geometric constraints and be consistent with the chosen areas. Radiation often acts alongside [convection](topic.html?id=convection-intro) and [conduction](topic.html?id=fourier-conduction), so compare all modes before neglecting one. The DOE radiant-heat chapter distinguishes ideal blackbody emission from gray-body and geometry effects.

An opaque surface can reflect incident radiation as well as emit its own thermal radiation. In an enclosure, neighboring surfaces can return energy by reflection, which is why one isolated-surface coefficient cannot represent every furnace or room configuration.
