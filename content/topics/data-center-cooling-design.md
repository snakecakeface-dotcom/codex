---
id: data-center-cooling-design
title: Data-center cooling system design
domain: Data Centers
status: outline
blurb: Frame reliable data-center cooling choices around environmental requirements,
  load profiles, heat rejection, control, and opportunities for useful heat recovery.
tags:
- data-centers
- cooling
- thermal-management
- heat-reuse
methodologies:
- conservation-laws
- transport-phenomena
- systems-engineering
- reliability-methods
- risk-safety
- optimization-simulation
requires:
- si-units
- first-law-thermo
- heat-exchangers-lmtd
- effectiveness-ntu
- requirements-interfaces
- reliability-overview
- systems-engineering-overview
- verification-validation
citations:
- cite.datacenter.doe-design-guide
equations:
- eq.datacenter.cooling_load
- eq.datacenter.cop_cooling
- eq.datacenter.pue
- eq.datacenter.cooling_degree
- eq.datacenter.wue
- eq.datacenter.delta_t_aisle
- eq.datacenter.cooling_degree_days_idea
- eq.datacenter.cooling_tower_approach
---

# Data-center cooling system design

Cooling is an integrated facility subsystem: it must maintain equipment conditions while meeting availability, maintainability, energy, water, safety, and environmental objectives. The [DOE Best Practices Guide for Energy-Efficient Data Center Design] (`cite.datacenter.doe-design-guide`) discusses design practices and refers to ASHRAE environmental guidance. Treat that environmental envelope as a requirement source to consult for the applicable equipment and operating class; do not substitute generic or invented temperature and humidity limits. This is a pathway for engineering decisions, not a site-specific design. Start with [thermal loads and metrics](topic.html?id=data-center-thermal-loads-and-metrics), and connect opportunities to the [cooling and heat reuse pathway](topic.html?id=data-center-cooling-heat-reuse).

## Requirements, architecture, and capacity

Translate allowable IT inlet conditions, environmental conditions, availability targets, maintenance modes, growth scenarios, and water or carbon constraints into verifiable requirements and interfaces. Compare air-cooled arrangements with liquid cooling, including direct-to-chip, based on rack heat flux, equipment compatibility, facility distribution, leak management, service access, and temperature quality needed downstream. Hot- and cold-aisle containment can reduce mixing and improve separation of supply and return streams, but effectiveness depends on sealing, airflow management, and operating practice.

Size for present and credible future loads, including peak conditions, load ramps, redundancy after a failure or during maintenance, and efficient control at part load. Check both installed capacity and the capacity actually available in each operating configuration. Air-side or water-side economizers can use favorable ambient conditions to reduce mechanical cooling, subject to climate, filtration, moisture, water, and control constraints. Heat rejection may use cooling towers, which rely on evaporative water use, or dry heat rejection, which avoids that evaporation but faces ambient-temperature and equipment-size tradeoffs. Thermal storage can shift cooling production and help manage peaks, but adds storage, charging, discharging, and control requirements. Apply [heat exchanger analysis](topic.html?id=heat-exchangers-lmtd) and [effectiveness-NTU methods](topic.html?id=effectiveness-ntu) to evaluate heat-transfer interfaces and operating ranges.

## Control, monitoring, and reuse interface

Controls coordinate air or coolant flow, supply temperatures, equipment staging, economizer transitions, storage dispatch, alarms, and failover. Define safe fallback states and ensure sensor placement and control authority cover relevant zones and branches. Monitor IT and facility power, temperatures, humidity where relevant, flow, pressure, valve and fan/pump status, water use, and alarms at intervals that reveal transients as well as annual trends. Verification should demonstrate required environmental conditions under representative peak, part-load, maintenance, and failure scenarios; operating evidence should update assumptions about real profiles and uncertainty.

Cooling return-stream temperature is an important heat-reuse interface: a warmer usable return can improve the feasibility of downstream heat recovery, but is constrained by IT equipment limits, heat-exchanger approach, flow, seasonal conditions, and the receiving heat user's demand and temperature. Assess the full coupled system rather than optimizing cooling efficiency alone. DOE guidance (`cite.datacenter.doe-design-guide`) provides a design reference; site-specific engineering must resolve environmental requirements, reliability, water availability, energy boundaries, and reuse economics.
