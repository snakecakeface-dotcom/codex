---
id: ideal-gas
title: Ideal gas model
domain: Mechanical
status: outline
blurb: Use the ideal-gas equation of state within its dilute-gas validity range.
tags:
- thermo
- gas
methodologies:
- constitutive-relations
- property-models
equations:
- eq.thermo.ideal_gas
- eq.thermo.ideal_gas_state
- eq.thermo.gamma
- eq.thermo.speed_of_sound_ideal
- eq.energy.isothermal_compress_work
- eq.thermo.cp_cv
- eq.thermo.polytropic
- eq.thermo.isentropic_relation
citations:
- cite.mechchem-nasa-mass-flow
requires:
- first-law-thermo
- algebra-essentials
---

# Ideal gas model

An ideal gas is a constitutive model relating pressure, temperature, amount, and volume. The molar form is [eq.thermo.ideal_gas]; for mass-specific calculations, replace amount of substance by mass and use the specific gas constant for the gas mixture. Density follows from pressure divided by the specific gas constant and absolute temperature. Pressure must be absolute, and temperature must be in kelvin.

## Worked density estimate

For dry air near 100 kPa and 300 K, using a specific gas constant near 287 J/(kg·K), the ideal-gas density estimate is about 1.16 kg/m³. This is a state-property estimate, not a prediction of a flow rate. In a steady duct, density changes can alter local velocity while continuity preserves mass flow; see [continuity](topic.html?id=continuity-equation) and [compressible flow](topic.html?id=compressible-flow-intro).

## When to trust the model

The approximation is most useful when intermolecular interactions and molecular volume are small relative to the gas's thermal motion and available volume. It can be inaccurate at high density, near condensation, or in regions where real-gas effects matter. Mixtures can often be treated as ideal using a mixture gas constant when conditions support it. The equation does not provide heat capacity, enthalpy, or entropy by itself; those require additional property models, and calorically perfect-gas relations further assume constant specific heats.

For steam near saturation, use a real-water formulation such as IAPWS rather than extrapolating the ideal-gas approximation. [Steam tables](topic.html?id=steam-tables) provide phase-aware properties. For energy conservation, pair an equation of state with the [first law](topic.html?id=first-law-thermo); the state relation alone cannot determine heat or work.

For mixtures, the specific gas constant depends on composition, so a value for pure air should not be used for a steam-rich or fuel-gas stream without checking the mixture. Near a dew point, the presence of even a small condensate fraction invalidates a single-phase ideal-gas treatment for the whole stream.
