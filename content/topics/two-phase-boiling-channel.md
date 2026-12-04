---
id: two-phase-boiling-channel
title: Two-phase flow in heated channels
domain: Nuclear
status: outline
blurb: Interpret vapor quality, flow regimes, boiling onset, and thermal-hydraulic
  limits in heated channels.
tags:
- two-phase
- boiling
methodologies:
- nuclear-methods
requires:
- fuel-rod-conduction
- steam-tables
- convection-intro
equations:
- eq.chemical.mass_balance
- eq.thermo.steady_energy_balance
- eq.nuclear.boiling_crisis_qcrit_idea
- eq.nuclear.void_fraction
- eq.thermo.quality
- eq.nuclear.linear_power_peak
citations:
- cite.mechchem-doe-two-phase
- cite.mechchem-iapws-if97
- cite.mechchem-doe-boiling
---

# Two-phase flow in heated channels

Heating a liquid channel can produce bubbles and eventually a liquid–vapor mixture. Vapor quality is the vapor mass fraction of a saturated mixture; it is not the same as void fraction, which is the fraction of channel volume occupied by vapor. The phases have different densities, so a small vapor mass fraction can correspond to a much larger volume fraction. Both mass and energy balances are needed to follow how heating changes mixture state along the channel.

## Flow regimes and heating

At low vapor content, dispersed bubbles may move within a continuous liquid. As vapor production and coalescence increase, slug or intermittent structures can appear; at higher vapor flow, annular patterns may form with a liquid film at the wall and vapor-rich core. Actual pattern depends on mass flux, pressure, heat flux, geometry, and orientation. The DOE two-phase-flow chapter warns that single-phase pressure-loss relations do not simply transfer to two-phase flow and describes increased friction and flow instability.

In a heated reactor channel, the coolant enthalpy rises along the heated length. Saturation conditions and water/steam properties are obtained from [steam tables](topic.html?id=steam-tables). Onset of nucleate boiling occurs when wall conditions permit bubbles to form; departure from nucleate boiling or critical heat flux marks a serious degradation of heat transfer and must be evaluated with validated safety methods, not a simple single-phase convection coefficient.

## Limits and safety

Two-phase flow can redistribute mass and heat, oscillate, or reverse direction. Vapor blanketing can sharply reduce heat removal from a hot surface. Flow regime maps, void-fraction models, pressure-drop closures, and critical-heat-flux correlations are empirical and restricted to tested ranges. A conceptual channel sketch is not a reactor safety analysis. Keep thermal conduction through the fuel and cladding coupled to coolant convection and boiling; see [fuel-rod conduction](topic.html?id=fuel-rod-conduction) and [convection](topic.html?id=convection-intro).

A channel-average quality can conceal a strongly nonuniform radial distribution: a vapor core and liquid wall film may coexist even when the bulk mixture appears modestly wet. Local wall wetting and heat flux therefore matter for thermal limits. Detailed prediction requires validated subchannel or system codes and documented uncertainty, not a single bulk quality alone.
