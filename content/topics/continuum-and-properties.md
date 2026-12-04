---
id: continuum-and-properties
title: Continuum hypothesis & fluid properties
domain: Mechanical
status: outline
blurb: Model fluid fields using density, viscosity, and scale-aware continuum assumptions.
tags:
- fluids
- properties
methodologies:
- continuum-fields
- transport-phenomena
requires:
- si-units
- algebra-essentials
equations:
- eq.fluids.reynolds_number_pipe
- eq.mech.density_def
- eq.mech.pressure_def
- eq.mech.newtons_second
- eq.mech.work_energy
- eq.mech.power_force_velocity
- eq.mech.potential_energy_grav
- eq.fluids.dynamic_viscosity_def
citations:
- cite.mechchem-nist-fluid-data
- cite.mechchem-doe-continuity
---

# Continuum hypothesis & fluid properties

The continuum hypothesis treats matter as smoothly distributed at engineering scales, so fields such as pressure, temperature, velocity, and density can be assigned at each location. Molecules remain discrete; the continuum model works when the characteristic length is large compared with molecular mean free path. In rarefied gases, microchannels, or very low pressures, that scale separation may fail and kinetic models can be needed.

## Property choices

Density is mass per volume; specific volume is its reciprocal. Dynamic viscosity measures resistance to shear, while kinematic viscosity divides dynamic viscosity by density. Thermal conductivity and heat capacity govern heat transport and storage; diffusivity characterizes molecular spreading. These values depend on state and material. Use absolute pressure for equations of state, consistent units, and properties at representative local conditions rather than assuming a tabulated value is universal. NIST's Thermophysical Properties of Fluid Systems offers data for selected fluids, including density, viscosity, heat capacity, enthalpy, and thermal conductivity.

The pipe Reynolds number in [eq.fluids.reynolds_number_pipe](topic.html?id=reynolds-number) compares inertial and viscous effects using a characteristic length. Its value helps select flow correlations, but the transition region is not a perfectly sharp universal boundary; geometry, disturbances, and inlet conditions affect behavior.

## Example and limitations

For water in a 20 mm pipe moving at 1 m/s, estimate Reynolds number using [eq.fluids.reynolds_number_pipe] with density 1000 kg/m³ and dynamic viscosity 1.0 mPa·s: the result is 20,000. The units cancel, leaving a dimensionless number. The numerical result is only as reliable as the chosen temperature-dependent properties and the assumption of a Newtonian continuum.

Property models also have domains. Ideal-gas relationships are useful at sufficiently low density and away from condensation; steam tables or a validated real-fluid formulation are preferable near saturation. For how property values enter conservation models, see [continuity](topic.html?id=continuity-equation) and [ideal gas](topic.html?id=ideal-gas).

The continuum assumption is also a modeling decision, not merely a convenient drawing convention: averaging molecular behavior over a small representative volume must still leave that volume large relative to molecular spacing and small relative to the device. Engineers revisit this scale check for vacuum equipment and microfluidic devices.
