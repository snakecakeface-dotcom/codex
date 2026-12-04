---
id: data-center-waste-heat-characterization
title: Characterizing data-center waste heat
domain: Data Centers
status: outline
blurb: Bound the recoverable heat resource by temperature, duty, flow, quality, timing,
  distance, and the needs of a real sink.
tags:
- data-centers
- waste-heat
- thermal-energy
- heat-recovery
methodologies:
- transport-phenomena
- conservation-laws
- systems-engineering
- reliability-methods
- optimization-simulation
requires:
- first-law-thermo
- heat-exchangers-lmtd
- effectiveness-ntu
- energy-systems-overview
- requirements-interfaces
- reliability-overview
citations:
- cite.datacenter.doe-design-guide
equations:
- eq.datacenter.heat_recovery_fraction
- eq.datacenter.cooling_load
- eq.datacenter.ite_load
- eq.datacenter.cooling_degree
- eq.datacenter.whue
---

# Characterizing data-center waste heat

A data center rejects heat as a consequence of converting electrical power into computation and facility services, but facility heat rejection is not automatically a usable thermal resource. Recoverable heat depends on the temperature and stability of the source, heat-transfer interfaces, practical delivery conditions, and a nearby demand that can accept it. The DOE/FEMP design guide discusses waste-heat reuse and the value of higher cooling-loop temperatures (`cite.datacenter.doe-design-guide`); project characterization must turn that general opportunity into measured, time-resolved source and sink conditions.

## Define the source at its interfaces

Inventory the heat-rejection streams separately: server air or liquid outlet, cooling-loop water, heat-rejection equipment, and any intermediate exchangers. For each stream measure or establish its supply and return temperatures, mass or volumetric flow, pressure, heat capacity or composition, and hourly/seasonal duty over representative operating conditions. Use energy balances and measured flow-temperature differences rather than assuming that electrical input equals continuously recoverable heat. Identify source variation with IT load, control sequence, maintenance, ambient weather, and operating mode; record data coverage and uncertainty.

Assess quality as well as quantity. Determine whether the source is clean water, treated fluid, air, or another medium, and account for fouling, corrosion, leakage consequences, filtration, water chemistry, and any contamination risk across the proposed boundary. A heat exchanger can preserve fluid separation while introducing thermal resistance, pressure drop, controls, maintenance, and an additional failure interface. The methods in [heat exchangers and LMTD](topic.html?id=heat-exchangers-lmtd) and [effectiveness–NTU](topic.html?id=effectiveness-ntu) help compare approaches and effectiveness without confusing exchanger capacity with annual useful heat.

## Bound deliverability against a real demand

For every candidate sink, specify required delivery temperature, flow, pressure, duration, ramping, return temperature, and permissible interruption. Compare source and sink temperatures using exchanger approach temperatures and account for the temperature lift required by a heat pump; lift changes both achievable delivery and compressor work. Then include piping distance, route, elevation, insulation, pumping, thermal losses, crossing rights, connection capacity, and the cost and ownership of infrastructure. A low-temperature source may need upgrading, while a nominally adequate peak duty may be unusable if it does not coincide with demand.

Construct an hourly or finer time series for available source duty and sink demand, including seasonal schedules, planned outages, maintenance windows, and credible future changes. Distinguish heat captured, heat delivered, and heat actually displaced at the receiving system. Report recoverable fraction only relative to explicit temperature, time, network, and reliability boundaries; do not assume all facility heat can be delivered. Include backup or bypass arrangements so computing cooling remains protected when the heat user, network, or recovery equipment is unavailable. See [data-center district heating](topic.html?id=data-center-district-heating), [agricultural heat use](topic.html?id=data-center-agricultural-heat-use), and [low-grade heat power generation](topic.html?id=data-center-waste-heat-power-generation) for different sink constraints.

## Evidence and system boundary

Meter thermal flow and temperatures on both sides of the recovery boundary, plus electricity used by pumps, fans, controls, and heat pumps. Reconcile these data with facility and receiving-system energy meters; state the baseline, reporting interval, sensor uncertainty, and treatment of backup heat. Carbon and cost comparisons must use the displaced marginal heat source, electricity mix and timing, distribution losses, and the selected accounting boundary. Heat-reuse decisions belong within [energy systems analysis](topic.html?id=energy-systems-overview), interface definition, and reliability planning—not as a standalone equipment efficiency claim.