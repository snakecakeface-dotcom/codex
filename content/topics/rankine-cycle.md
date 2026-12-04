---
id: rankine-cycle
title: Rankine cycle
domain: Mechanical
status: outline
blurb: Analyze a vapor power cycle through boiler, turbine, condenser, and pump states.
tags:
- thermo
- cycles
methodologies:
- thermodynamic-cycles
requires:
- steam-tables
- second-law-thermo
equations:
- eq.thermo.steady_energy_balance
- eq.thermo.entropy_balance
- eq.thermo.rankine_efficiency
- eq.thermo.rankine_net_work
- eq.energy.carnot
citations:
- cite.mechchem-iapws-if97
- cite.mechchem-doe-energy
---

# Rankine cycle

The Rankine cycle is a vapor power cycle built from four idealized components: a pump raises condensate pressure, a boiler adds heat, a turbine expands vapor to produce shaft work, and a condenser rejects heat. A real plant has pressure losses, finite efficiencies, heat leaks, and auxiliary loads, so the ideal cycle is a reference rather than a literal operating map.

## State-by-state analysis

Label the four states at pump inlet, pump outlet, turbine inlet, and turbine outlet. Obtain water/steam enthalpy and entropy from [steam tables](topic.html?id=steam-tables), not from an ideal-gas model in the two-phase region. For each steady component, apply the control-volume first law; the turbine's specific work is approximately inlet enthalpy minus outlet enthalpy when heat loss and kinetic/potential changes are negligible. The pump requires work input, often estimated from liquid specific volume and pressure rise for an incompressible liquid. Boiler heat addition and condenser rejection follow from enthalpy changes.

Net cycle work equals turbine work minus pump work; thermal efficiency compares net work output with boiler heat input. Entropy provides a second-law check: an ideal adiabatic turbine is isentropic, while a real adiabatic turbine generates entropy and delivers less work for the same inlet and exit pressure.

## Example reasoning

If a turbine exhaust state at its specified pressure lies inside the saturation dome, steam quality can be inferred from its entropy or enthalpy relative to saturated liquid and vapor values. A low quality indicates substantial liquid content and may raise blade erosion concerns. The state must still satisfy the turbine's actual efficiency model and moisture constraints.

## Limits and cross-links

Cycle results depend on the chosen pressure levels, turbine and pump efficiencies, superheat or reheat, and feedwater heating. Verify each state lies within the property model's validity domain and keep enthalpy units consistent. The IAPWS industrial formulation is designed for water and steam properties over specified regions. See [second law](topic.html?id=second-law-thermo) for entropy generation and [process energy balances](topic.html?id=energy-balances-process) for component accounting.
