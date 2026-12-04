---
id: power-grid-basics
title: Power grid basics
domain: Energy
status: outline
blurb: Generation, transmission, distribution, and operational balancing form an interconnected
  power system.
tags:
- grid
- power
methodologies:
- circuit-analysis
- systems-engineering
requires:
- energy-systems-overview
- ac-phasors
citations:
- cite.grid-eia
equations:
- eq.elec.electrical_power
- eq.energy.capacity_factor
- eq.energy.electrical_energy
- eq.energy.heat_rate
- eq.elec.three_phase_power
- eq.elec.power_factor
- eq.elec.transformer_ratio
- eq.energy.capacity_credit_idea
- eq.elec.power_triangle
- eq.elec.power_factor_correction
- eq.energy.storage_duration
---

# Power grid basics: a coordinated network

The electric power system comprises generating resources, high-voltage transmission, substations, distribution networks, and customer loads. These elements operate together: dispatch schedules and network constraints must keep supply and demand balanced, while protection systems isolate faults and operators maintain acceptable voltage and frequency. See the broader [energy systems overview](topic.html?id=energy-systems-overview) and [AC phasors](topic.html?id=ac-phasors) for circuit foundations.

## From generation to customer

Transformers raise voltage for efficient long-distance transfer and lower it for local distribution and use. Transmission lines connect regions and large generators; distribution feeders connect substations to homes and businesses. Real networks have limits: thermal loading, voltage behavior, stability, equipment outages, and rights-of-way can constrain transfers even when generation capacity exists elsewhere. Interconnection studies evaluate a proposed generator or load against these limits rather than treating the grid as an unlimited bus.

The system operator balances changing demand and variable generation through dispatchable generation, reserves, storage, demand response, and interregional exchange. Frequency reflects active-power balance across a synchronous area; voltage is shaped by reactive-power behavior and network conditions. They are related operational quantities but are not interchangeable control knobs. Inverter-based resources have distinct control capabilities and grid-code requirements, so simple synchronous-machine intuition must be applied carefully.

## A practical example

If a new 50 MW industrial load connects to a feeder, the key question is not just whether 50 MW of generation exists. Engineers examine coincident peak demand, transformer and conductor ratings, voltage drop, fault levels, protection coordination, power quality, and upstream substation and transmission capacity. A thermal upgrade can solve one constraint while shifting another; load management or a different connection point may also be considered. Study results depend on scenarios and assumptions, which should be recorded and tested against operating conditions.

## Reliability and boundaries

Generation adequacy asks whether resources are sufficient over time; network adequacy asks whether power can be delivered; operational security asks whether the system can withstand disturbances. Reliability planning and market arrangements differ across jurisdictions. This primer does not prescribe operating limits or replace local grid codes, utility studies, protection engineering, or real-time operator procedures.

**Related topics:** [Renewables and storage](topic.html?id=renewables-storage-intro), [Energy systems](topic.html?id=energy-systems-overview).
