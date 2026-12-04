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

District heating aggregates space heat and domestic hot water on a shared network. A data center can
feed that network directly when its loop is hot enough after exchanger approach and pipe loss, or it
can feed a heat pump that lifts the temperature. This article answers which of those paths is even
available, how much of the rejected heat is captured versus sold, and what has to stay true so IT
cooling does not depend on the network.

A central plant, insulated pipes, and customer substations are one service, not an exchanger bolted
to a condenser [cite.datacenter.heatreuse-doe-district-energy]. The DOE/FEMP data-center guide
treats waste-heat reuse as a design opportunity that depends on cooling temperatures
[cite.datacenter.doe-design-guide]. Heat-pump selection and lift are a separate design problem
[cite.datacenter.doe-heatpump-guide]. Start from measured streams in [Characterizing data-center
waste heat](topic.html?id=data-center-waste-heat-characterization).

## Three ways to touch the network

| Path | Temperature test | What you buy | What you must not claim |
|---|---|---|---|
| Direct supply | Source after approach stays above the network supply | An exchanger, pumps, a contract | That a 40 °C loop makes 90 °C water |
| Return preheat | Source after approach stays above the network return | A smaller exchanger; the boiler finishes the rise | That preheat displaced the boiler's whole fuel |
| Heat pump | Lift from source to supply is inside the machine's envelope | Compressor electricity and \(Q_H\) | That \(\mathrm{COP}_H\) is waste heat, or that it is \(1/\eta_{\mathrm{C}}\) |

Pick the row from hourly supply and return data, not from the network's name. A network that is "low
temperature" on a brochure and 85 °C on a January morning is an 85 °C network for that hour.

## Network temperatures decide the path

Older hot-water networks often supply on the order of 80–120 °C and return warmer than a data-center
loop. Newer lower-temperature networks are often discussed around 50–70 °C supply and cooler
returns, sometimes near 25–40 °C. Basis: ranges used in district-energy practice, not a requirement
that any named city must meet. Steam networks sit hotter still and are a poor match for data-center
heat without a large lift.

Direct exchange can deliver heat only when the source, after approach and distribution loss, still
exceeds the temperature the network needs at the point of injection. Sometimes that point is a
preheat of the return while a boiler or another plant finishes the rise. Sometimes the data-center
loop is simply too cold and exchange moves no heat because the network return is already warmer than
the source.

The screening supply temperature is a single approach subtraction, discussed on the agricultural
page. Here the test is stricter: compare source outlet and network supply and return across the
year, not at one design hour. Summer network supply may be only domestic hot water. Winter supply
may be at its highest temperature exactly when a dry cooler is also at its most comfortable, or the
reverse if the cooling plant resets upward in cold weather. Do not pick the path from a nameplate
duty or a single brochure temperature.

Rate the exchanger with [Heat exchangers and LMTD](topic.html?id=heat-exchangers-lmtd) and
[Effectiveness–NTU](topic.html?id=effectiveness-ntu). A high effectiveness at a tiny temperature
difference is a large, fouling-sensitive exchanger. Leave a cleaning margin in the approach you
promise the contract.

## Heat-pump lift is metered work

When exchange cannot reach the network supply, a heat pump raises delivered temperature. Heating COP
over a consistent metering period is useful heat delivered divided by work input
[eq.datacenter.cop_heat_pump]:

$$
\mathrm{COP}_H=\frac{Q_H}{W}
$$

[eq.datacenter.cop_heat_pump] assumes the heat and the work cover the same period. It does not say
whether \(W\) includes source pumps, network pumps, or only the compressor. Write the boundary down
or two machines with the same compressor will show different COPs.

Order of magnitude: large heat pumps on a modest lift often run with \(\mathrm{COP}_H\) of a few
units, sometimes around 3–6 when the lift is modest and the machine is in its envelope, and lower
when the lift is several tens of kelvin. Basis: industrial heat-pump practice, not a catalog you can
paste onto a 30 °C to 100 °C jump. Part load, refrigerant limits, and oil return or defrost on some
machines all move the annual value off the design point. The electrical input is a real purchase. It
belongs in the energy and carbon balance next to the fuel the network did not burn.

The Carnot factor below is not this COP. Do not divide delivered heat by the Carnot factor and call
the result electricity saved, and do not treat \(\mathrm{COP}_H\) as a second-law efficiency.

## Work potential of a low-temperature loop

The ideal work fraction of heat rejected at one uniform temperature is [eq.datacenter.exergy_heat]:

$$
\eta_{\mathrm{C}}=1-\frac{T_0}{T_h}
$$

[eq.datacenter.exergy_heat] assumes uniform \(T_h\). Temperatures are absolute. For \(T_h=313\
\mathrm{K}\) (40 °C) and \(T_0=273\ \mathrm{K}\), \(\eta_{\mathrm{C}}=1-273/313=0.128\). About 13%
of the heat is ideal work relative to that ambient. A district network does not want that work. It
wants the other 87% as heat, provided the temperature fits. The factor explains why selling heat
usually beats generating power from the same loop, and it says nothing about whether 40 °C water can
enter a 90 °C main. See [Power generation from data-center waste
heat](topic.html?id=data-center-waste-heat-power-generation) for the power-cycle version of the same
limit.

The factor fails when the loop glides across a wide temperature range and one \(T_h\) is a fiction.
Evaluate it at the temperature where heat actually crosses into the recovery exchanger.

## Captured heat versus heat the network metered

Heat captured over heat rejected is [eq.datacenter.heat_recovery_fraction]:

$$
f_{\mathrm{rec}}=\frac{Q_{\mathrm{recovered}}}{Q_{\mathrm{rejected}}}
$$

[eq.datacenter.heat_recovery_fraction] needs one boundary. Recovery at the skid includes heat that
later leaks from the distribution pipe or sits in a tank.

Heat the scheme actually reused is [eq.datacenter.whue]:

$$
\mathrm{WHUE}=\frac{Q_{\mathrm{reused}}}{Q_{\mathrm{reject}}}
$$

[eq.datacenter.whue] is the sibling ratio at the reuse meter. The two numbers diverge by pipe loss,
storage standby, and any heat the heat pump pulls from ambient or from a second source. A heat
pump's \(Q_H\) can exceed the data-center heat it absorbed, because the compressor work and any
ambient source show up as delivered heat. That extra is not data-center waste heat. If WHUE is
allowed to count it inside \(Q_{\mathrm{reused}}\) while \(Q_{\mathrm{reject}}\) is only the data
center, the ratio can exceed 1 and stop meaning "fraction of reject heat." Keep data-center heat,
compressor work, and ambient source as separate streams.

Space-heating demand follows weather and is often smallest in the season when some cooling plants
are hottest, or the opposite when a winter economizer drops loop temperature. Domestic hot water is
a smaller, steadier sink. Storage covers hours, not a season, unless the tank and the temperature
band are honestly large. A 500 m³ water store over a 20 K useful band holds on the order of
\(500\times 10^3\times 4{,}180\times 20\approx 42\ \mathrm{GJ}\), about 12 MWh. That is a few hours
of a multi-megawatt network, not January. Basis: liquid water specific heat, about 4.18 kJ/(kg·K).

## The pipe is the project

A thermally willing source is unused if the network is missing or far away. Route length, diameter,
temperature class, pumping, crossings, land rights, and construction disruption dominate cost once
the trench is longer than the mechanical room. Identify who funds, owns, operates, and replaces the
exchanger, the heat pump, the pipes, the meters, and the controls. The boundary often crosses a
data-center owner, a municipal or private network, and many buildings. Each interface needs a
temperature, a flow, a fault behavior, and an owner, in the sense of [Requirements and
interfaces](topic.html?id=requirements-interfaces).

Pumping should be estimated before the route is treated as a detail. Water carries about 4.2 kW per
(kg/s) per kelvin. Delivering 1 MW across a 8 K network-side rise needs on the order of 30 kg/s. A
kilometre of that flow is a pump, a trench, and a leak response, and the pump electricity reduces
the fuel you thought you displaced.

Quantify heat delivered to customers and fuel or generation displaced, including network losses and
hours on backup boilers. A connection that only runs during the network's peak may still be
valuable, and it will show a low annual WHUE. Report both the connected-hour performance and the
annual utilization.

## Contract, bypass, and the cooling priority

IT cooling remains the primary service. The contract should state minimum and maximum temperature
and flow, the delivery schedule, metering and settlement, maintenance, outage notice, curtailment,
backup heat, and what happens when either party is down. Provide isolation and an alternate
rejection path so a district outage cannot take the racks with it. The network needs its own backup
so a data-center trip does not drop customer heat below the agreed floor.

Permits depend on jurisdiction: utility interconnection, building and pressure-equipment rules,
environmental and water conditions, and rights of way. This article does not list them. Measure
delivered heat and the electricity used by pumps and heat pumps. Keep time-aligned source and
customer data. Evaluate cost and emissions from the displaced marginal heat source, the timing and
carbon intensity of electricity, network losses, and the operational counterfactual. Do not claim
that all rejected facility heat can be sold.

## Checkable example

**Checkable example.** Condenser-side water is available at \(T_h=40\ ^\circ\mathrm{C}=313\
\mathrm{K}\). Winter ambient used for the work ceiling is \(T_0=273\ \mathrm{K}\).

\[
\eta_{\mathrm{C}}=1-\frac{273}{313}=0.128
\]

[eq.datacenter.exergy_heat]. On a 2.0 MW reject stream the ideal work ceiling is about 0.26 MW. The
network's winter supply is 70 °C and its return is 35 °C. Direct exchange from 40 °C cannot make 70
°C supply. It can nibble a return that is below 40 °C, and it cannot do much once the return is 35
°C and approach takes another 5 K. The path chosen is a heat pump.

Over a metered winter hour the condenser rejects \(Q_{\mathrm{rejected}}=2.0\ \mathrm{MWh}\). The
skid captures 1.6 MWh from that stream.

\[
f_{\mathrm{rec}}=\frac{1.6}{2.0}=0.80
\]

[eq.datacenter.heat_recovery_fraction]. The heat pump draws \(W=0.40\ \mathrm{MWh}\) and delivers
\(Q_H=1.90\ \mathrm{MWh}\) into the network. Of that delivery, 1.50 MWh is still attributable to the
data-center stream after pipe loss. The rest is compressor work that crossed into the network.
Settlement meters 1.50 MWh as reused data-center heat.

\[
\mathrm{COP}_H=\frac{1.90}{0.40}=4.75
\]

[eq.datacenter.cop_heat_pump], with \(Q_H\) equal to all heat the pump delivered, not only the
data-center portion.

\[
\mathrm{WHUE}=\frac{1.50}{2.0}=0.75
\]

[eq.datacenter.whue]. Using 1.90 in the numerator would mix compressor work into a waste-heat
fraction and report 0.95. Using the skid's 1.6 would ignore the pipe. The COP of 4.75 is not
\(1/0.128\). The Carnot factor and the COP answer different questions: work ceiling versus heat
delivered per unit electricity at this hour.

If the network can take that 1.50 MW for 2,000 winter hours and nothing in summer, annual reused
data-center heat is 3,000 MWh. A flat 2.0 MW reject over 8,760 hours is 17,520 MWh, and the annual
WHUE is \(3{,}000/17{,}520=0.17\). The hourly 0.75 is the performance of a connected hour. The
annual 0.17 is the utilization.

## Failure modes

The scheme fails open in a few repeatable ways:

- Direct exchange specified against summer loop temperature and winter network supply, a pair of hours that never occur together.
- \(\mathrm{COP}_H\) taken from a catalog lift and applied to a colder source or a hotter supply.
- \(\eta_{\mathrm{C}}\) reported as the fraction of heat the network will buy.
- WHUE allowed to exceed the data-center contribution because compressor work was left in \(Q_{\mathrm{reused}}\).
- \(f_{\mathrm{rec}}\) at the skid quoted as heat sold.
- No ambient bypass, so a network shutdown overheats the hall.
- No network backup, so a data-center maintenance window is a customer outage the contract did not price.
- One annual energy total hiding a summer in which the valve was shut.
- Fouling that widens approach until the promised supply temperature is gone and nobody revises the COP.

The uniform-\(T_h\) factor does not apply to a refrigerant condenser with a large glide. The COP
definition does not apply to a period that mixes electric resistance heat into \(Q_H\) unless that
electricity is inside \(W\). A preheat-only connection does not displace the boiler's full fuel if
the boiler still has to finish a large temperature rise; count the displaced fuel from the boiler's
actual reduction, not from the heat meter alone.

## Limits and links

Network temperatures, COP, and annual hours are site data. Nothing here authorizes a trench, a
refrigerant choice, or a tariff. Compare this sink with [Agricultural uses for data-center waste
heat](topic.html?id=data-center-agricultural-heat-use) and [Power generation from data-center waste
heat](topic.html?id=data-center-waste-heat-power-generation) on the same reject meter. Cooling
choices that set \(T_h\) are in [Data-center cooling system
design](topic.html?id=data-center-cooling-design). Wider boundaries sit in [Energy systems
overview](topic.html?id=energy-systems-overview) and [Reliability
overview](topic.html?id=reliability-overview).
