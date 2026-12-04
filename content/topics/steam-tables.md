---
id: steam-tables
title: Steam tables & real properties
domain: Mechanical
status: outline
blurb: Obtain phase-aware water and steam properties from a validated formulation
  or tables.
tags:
- thermo
- IAPWS
methodologies:
- constitutive-relations
- property-models
requires:
- first-law-thermo
- pint-units
citations:
- cite.mechchem-iapws-if97
- cite.mechchem-nist-fluid-data
equations:
- eq.thermo.ideal_gas_state
- eq.thermo.enthalpy_def
- eq.thermo.quality
- eq.thermo.clapeyron_slope
---

# Steam tables & real properties

Steam tables provide thermodynamic properties of water across liquid, vapor, and two-phase regions. An equation-of-state formulation maps independent state variables, such as pressure and temperature, to specific volume, internal energy, enthalpy, entropy, and other properties. IAPWS-IF97 is recommended for industrial water/steam calculations and divides its validity range into regions with different equations. Within the saturation dome, pressure and temperature are not independent; at a given saturation pressure, the liquid and vapor states coexist at the saturation temperature.

## Reading the tables

For a compressed liquid, use pressure and temperature or an appropriate compressed-liquid model. For a superheated vapor, use pressure and temperature in the superheated table. At saturation, use pressure or temperature to find saturated-liquid and saturated-vapor values. A two-phase mixture's specific enthalpy can be determined from quality \(x\), the vapor mass fraction, and the saturated endpoint properties; quality is between zero and one only inside the equilibrium two-phase region.

## Example interpretation

If a state is reported at saturation pressure with enthalpy between saturated-liquid and saturated-vapor values, it is a wet mixture. The enthalpy lies between those endpoint values, and quality can be inferred from its position between them. If the enthalpy exceeds the saturated-vapor value at that pressure, the state is superheated rather than a saturated mixture. Check units, reference states, and the property pair before interpolating.

## Limits and linked use

Tables and software are only reliable within the underlying formulation's range and with valid input pairs. IAPWS-IF97 covers specified temperature and pressure regions; outside them, another formulation may be needed. NIST's fluid-property system provides data for selected fluids, while IAPWS is the governing source for its recommended water/steam formulation. Near critical conditions, property changes can be steep and coarse interpolation can mislead. Use the properties in [Rankine-cycle](topic.html?id=rankine-cycle) component balances and [two-phase channel](topic.html?id=two-phase-boiling-channel) analysis; do not substitute ideal-gas estimates near saturation.


Interpolation is safest within one table region and between nearby states; do not interpolate across the saturation boundary as though all properties varied smoothly. For an equilibrium mixture, use the saturated liquid and vapor endpoint values at the same pressure or temperature, then check that the inferred state remains inside the two-phase region.
