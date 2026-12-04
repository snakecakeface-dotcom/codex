---
id: energy-systems-overview
title: Energy systems overview
domain: Energy
status: outline
blurb: Follow energy from primary resources through conversion, networks, storage,
  and useful services.
tags:
- energy
- overview
methodologies:
- thermodynamic-cycles
- systems-engineering
requires:
- first-law-thermo
- electrical-power
citations:
- cite.energy-eia
equations:
- eq.energy.carnot
- eq.energy.capacity_factor
- eq.energy.heat_rate
- eq.energy.battery_energy
- eq.energy.betz_limit
- eq.energy.pv_power
- eq.energy.wind_power
- eq.energy.chp_efficiency
- eq.energy.efficiency_from_heat_rate
---

# Energy systems: follow the service, not just the fuel

An energy system links resources to services such as heat, mobility, illumination, computation, and industrial work. Its physical chain may include extraction or collection, conversion, storage, transmission, distribution, and end use. Each stage has capacity limits, losses, operating constraints, and environmental impacts. A generator’s output is not the same thing as useful service at the customer: conversion and network losses intervene, and the service itself can often be delivered more efficiently.

## Accounting across boundaries

The first law provides the accounting discipline: define a control volume, identify energy entering and leaving, and account for accumulation and conversion. Thermal plants convert fuel or nuclear heat to shaft work and electricity; wind and photovoltaic systems convert naturally varying flows directly to electricity; batteries shift electricity across time rather than creating primary energy. Link this overview to [first-law thermodynamics](topic.html?id=first-law-thermo), [electrical power](topic.html?id=electrical-power), and [renewables and storage](topic.html?id=renewables-storage-intro).

Compare alternatives using a consistent functional unit and time horizon. For example, a proposed battery may have enough nameplate energy for a four-hour discharge at rated power, but that statement says nothing by itself about round-trip losses, degradation, reserve margin, charging source, or whether the resource can meet a multi-day shortfall. Likewise, annual energy production does not show whether output coincides with demand. Keep energy (integrated quantity) distinct from power (rate), and distinguish installed capacity from delivered energy.

## System constraints and trade-offs

Reliability depends on resource adequacy, network capability, operational flexibility, fuel and equipment availability, and demand response. Planning therefore combines engineering models with economics, land and water constraints, safety, and environmental review. A system boundary matters: a local efficiency gain may shift energy use or emissions elsewhere, while a highly efficient component can still be poorly utilized.

No single metric ranks every design. State whether comparisons concern cost, emissions, reliability, resilience, energy access, or another objective, and expose assumptions about utilization and future conditions. The overview is a map, not a dispatch model or a life-cycle assessment.

**Related topics:** [Power grids](topic.html?id=power-grid-basics), [Renewables and storage](topic.html?id=renewables-storage-intro).
