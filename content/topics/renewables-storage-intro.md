---
id: renewables-storage-intro
title: Renewables and storage intro
domain: Energy
status: outline
blurb: Variable renewable generation and storage as complementary, time-dependent
  resources.
tags:
- renewables
- storage
methodologies:
- thermodynamic-cycles
- property-models
requires:
- energy-systems-overview
- first-law-thermo
citations:
- cite.renewables-eia
equations:
- eq.energy.capacity_factor
- eq.energy.battery_energy
- eq.energy.round_trip_efficiency
- eq.energy.carnot
- eq.energy.levelized_storage_cost
- eq.energy.betz_limit
- eq.energy.round_trip_storage
- eq.energy.pv_power
- eq.energy.wind_power
- eq.energy.carnot_cop_heat
- eq.energy.storage_duration
---

# Variable generation and storage

Wind and solar generation depend on weather and time of day; hydropower depends on water availability and operating constraints. These resources may be highly predictable over some horizons yet still vary in output. A grid must balance supply and demand continuously, so planners distinguish **energy** over a period from **power** at an instant, and installed capacity from output actually available when needed.

## Capacity factor is not availability

Capacity factor compares energy produced over a time interval with the energy that would have been produced at continuous rated output during that interval. As a check, a 100 MW wind project producing 260,000 MWh in a non-leap year has average power of about 29.7 MW (260,000/8,760) and capacity factor about 29.7%. It does not imply the project is available at 29.7% of hours, nor does it predict output in a particular hour. Weather, curtailment, outages, and measurement period affect the observed value.

Storage shifts energy in time. Its power rating describes charge/discharge rate; its energy rating describes stored amount. A 20 MW / 80 MWh device can nominally discharge at 20 MW for four hours, before accounting for usable state-of-charge range, conversion losses, degradation, and auxiliaries. Round-trip efficiency means output energy divided by input energy over a defined cycle; do not assume stored energy is returned without loss. Storage can provide ramping, reserves, or peak shifting when its controls, interconnection, and state of charge permit, but duration and recharge opportunity matter.

## Match the resource to the need

First characterize the timing and duration of the grid need, then assess transmission, flexible generation, demand response, geographic diversity, storage, and operational reserves together. Storage is not automatically the least-cost solution to every mismatch, and annual renewable energy does not guarantee adequacy during an extended low-output event. Compare options under consistent assumptions and include lifecycle, siting, safety, and environmental constraints.

See [energy systems](topic.html?id=energy-systems-overview) and [power-grid basics](topic.html?id=power-grid-basics) for the wider operating context.

**Related topics:** [Energy systems](topic.html?id=energy-systems-overview), [Power grid basics](topic.html?id=power-grid-basics).
