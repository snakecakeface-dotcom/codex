---
id: first-law-thermo
title: First law of thermodynamics
domain: Mechanical
status: outline
blurb: Track energy transfers and storage for closed systems and control volumes.
tags:
- thermo
methodologies:
- conservation-laws
requires:
- si-units
- integrals
equations:
- eq.thermo.steady_energy_balance
- eq.thermo.closed_first_law
- eq.thermo.ideal_gas
- eq.thermo.first_law_closed
- eq.energy.isothermal_compress_work
- eq.thermo.cp_cv
- eq.thermo.polytropic
concepts:
- concept.lumped_ode_balance
citations:
- cite.mechchem-doe-energy
---

# First law of thermodynamics

The first law is conservation of energy: energy crosses a system boundary as heat, work, or mass flow, and it can be stored or converted among internal, kinetic, and potential forms. It does not say whether a process can occur spontaneously; direction and irreversibility require the second law. The system boundary determines the accounting. A closed system exchanges heat and work but not mass; an open control volume also carries energy with entering and leaving streams.

## Closed and open systems

For a closed system, [eq.thermo.closed_first_law] states that the change in total stored energy equals heat added minus work done by the system under that sign convention. For a steady control volume, storage does not change, and energy flows with each mass stream as enthalpy plus kinetic and potential energy; use [eq.thermo.steady_energy_balance] with terms retained or omitted only when justified. In many process devices, elevation and speed terms are small compared with enthalpy, but pumps, nozzles, and turbines may require them.

## Example

A rigid insulated vessel receives 2 kg of a fluid whose specific internal energy rises by 15 kJ/kg. With no heat transfer and no boundary work, stored energy rises by 30 kJ. The first law determines that change, but not the final pressure or temperature without a property relation. For a flowing heater, by contrast, the steady energy increase is associated with the enthalpy rise of the stream; see [process energy balances](topic.html?id=energy-balances-process).

## Practice and limits

State whether quantities are per unit mass or rates, use a consistent positive direction, and close the balance only after identifying all transfers. Enthalpy contains internal energy and pressure-volume flow work; do not add flow work again when using stream enthalpy. The ideal-gas equation is a property model, not an energy balance. [Steam tables](topic.html?id=steam-tables) are needed for water/steam near saturation, while [second-law thermodynamics](topic.html?id=second-law-thermo) adds the entropy constraint. The DOE Fundamentals Handbook summarizes the conservation principle and distinguishes heat transfer from stored energy and work.
