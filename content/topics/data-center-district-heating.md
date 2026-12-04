---
id: data-center-district-heating
title: Data-center heat for district heating
domain: Data Centers
status: outline
blurb: Assess direct exchange or heat-pump delivery of data-center heat to a district
  network, including network fit, seasonality, contracts, and reliability.
tags:
- data-centers
- district-heating
- waste-heat
- heat-pumps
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
- cite.datacenter.doe-heatpump-guide
- cite.datacenter.heatreuse-doe-district-energy
equations:
- eq.datacenter.heat_recovery_fraction
- eq.datacenter.exergy_heat
- eq.datacenter.cop_heat_pump
- eq.datacenter.whue
---

# Data-center heat for district heating

District heating can aggregate buildings with space-heating or hot-water loads through a shared thermal network. Data-center reject heat may contribute directly when its temperature and flow satisfy the network and interface requirements, or be upgraded with a heat pump. A central plant, insulated distribution pipes, and customer connections form an integrated service, not simply an exchanger project (`cite.datacenter.heatreuse-doe-district-energy`). The DOE/FEMP data-center guide identifies waste-heat reuse as a design opportunity, while emphasizing the role of cooling temperatures (`cite.datacenter.doe-design-guide`).

## Direct exchange or heat-pump upgrade

Compare source outlet temperatures and flows with network supply and return temperatures across the year. Direct heat exchange is feasible only when the source can deliver the required network-side temperature after exchanger approach and distribution losses; in some networks it may preheat return water while another plant supplies the final temperature rise. A heat pump can raise source heat to a higher network supply level, but its electrical input, operating envelope, refrigerant and equipment constraints, and part-load behavior affect delivered heat and net system value. See [heat exchangers and LMTD](topic.html?id=heat-exchangers-lmtd), [effectiveness–NTU](topic.html?id=effectiveness-ntu), and [direct heat versus heat pumps](topic.html?id=data-center-waste-heat-power-generation). Neither path should be selected from a single nominal temperature or nameplate duty.

## Network fit and temporal match

Characterize the source as described in [data-center waste-heat characterization](topic.html?id=data-center-waste-heat-characterization). Compare hourly and seasonal heat availability with the district network's demand, supply/return profile, and existing plant dispatch. Space-heating demand commonly varies with outdoor conditions and may be lowest when cooling loads or data-center operation differ; domestic hot water or other loads may provide a more stable sink, but must be measured. Storage can shift heat in time only within its temperature, capacity, loss, and cost limits. Quantify actual heat delivered to customers and displaced fuel or generation, including network losses and backup operation.

A technically suitable source is of limited value if a network is absent or too distant. Assess route length, pipe size, temperature class, pumping, crossings, land access, connection rights, easements, construction disruption, losses, and likely new users. Identify who funds, owns, operates, maintains, and replaces the exchanger, heat pump, pipes, meters, and controls. The relevant system boundary may span a data-center property, municipal or private utility, and multiple customer buildings; establish requirements and responsibilities at every interface.

## Service, permits, and accountability

The data center's cooling service remains primary. Contractual terms should establish minimum and maximum temperature and flow, delivery schedule, metering and settlement, planned maintenance, outage notice, curtailment rights, backup heat, and consequences when either party is unavailable. Provide fail-safe isolation and a bypass or alternate rejection path so a district-side outage does not threaten IT cooling. Determine utility interconnection, building, environmental, water, pressure-system, and right-of-way approvals applicable to the location; requirements depend on jurisdiction and project configuration.

Measure delivered thermal energy and the electricity used by pumps and heat pumps, retain time-aligned source and customer data, and report the baseline and uncertainty. Evaluate cost and emissions using the displaced marginal heat source, electricity timing and carbon intensity, network losses, and the operational counterfactual. District heating is one possible destination among alternatives such as [agricultural heat use](topic.html?id=data-center-agricultural-heat-use) or [heat-to-power generation](topic.html?id=data-center-waste-heat-power-generation); compare them consistently and do not claim that all rejected facility heat can be sold or used.