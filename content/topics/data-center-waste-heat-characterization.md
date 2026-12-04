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

A data center turns electricity into computation and then into heat. That heat is a usable resource
only at a temperature, a flow, a cleanliness, a schedule, and a distance that some real sink can
accept. This article answers how to bound the resource: which stream you metered, how IT power
relates to heat, what a sensible \(\Delta T\) actually delivers, and why "recovered" and "reused"
are different fractions.

Facility heat rejection is not automatically a thermal product. The DOE/FEMP design guide discusses
waste-heat reuse and the value of warmer cooling loops [cite.datacenter.doe-design-guide].
Characterization turns that opportunity into time-resolved source and sink numbers. PUE, which is an
annual facility-to-IT energy ratio on the metrics page, does not appear in this bound. A low PUE can
coexist with a cool, unusable loop, and a higher PUE can coexist with a warm loop that a customer
can take.

## Which stream is worth metering

| Stream | Typical temperature quality | What the duty is close to | What it is a poor measure of |
|---|---|---|---|
| IT electrical sum | Not a temperature | \(P_{\mathrm{IT}}\) inside the named boundary | Heat a neighbor can buy |
| Server exhaust air | Often the high 20s to high 30s °C when contained | \(Q_{\mathrm{IT}}\) if the air actually picked it up | A clean liquid product |
| Rack or loop liquid | Warmest controlled liquid the IT gear allows; sometimes ~40–60 °C | Heat captured before the tower | Condenser heat, which is larger |
| Condenser water | Set by lift and tower or dry-cooler approach; often only modestly warm | \(Q_{\mathrm{IT}}\) plus compressor work | Server-inlet conditions |
| Tower or dry-cooler exhaust | Near the ambient sink by design | Heat you already decided to throw away | A reuse source |

Bands are order-of-magnitude facility practice so a screening study has somewhere to start. They are
not ASHRAE class limits. The DOE guide's point is that warmer loops are more reusable
[cite.datacenter.doe-design-guide]. If the only measured stream is the tower exhaust, the resource
has already been destroyed down to the ambient sink, and no later fraction can recover the
temperature.

## Name the stream before you name the megawatts

Inventory streams separately: server exhaust air, rack liquid outlet, chilled or condenser water,
dry-cooler air, and any intermediate exchanger. For each one, record supply and return temperature,
mass or volume flow, pressure, fluid (air, water, glycol), and duty over representative hours. A
single "waste heat temperature" for the building usually mixes a cold supply, a warm return, and an
outdoor sink.

The IT equipment load on a declared boundary is the sum of the device powers inside it
[eq.datacenter.ite_load]:

$$
P_{\mathrm{IT}}=\sum_i P_i
$$

[eq.datacenter.ite_load] assumes that boundary is consistent. Row PDUs plus the rack meters they
feed will double-count. Lighting and CRAH fans are not terms in the sum unless you deliberately put
them inside the boundary and say so.

If stored energy in the IT equipment is negligible, that electrical sum is approximately the heat
the IT equipment releases [eq.datacenter.cooling_load]:

$$
Q_{\mathrm{IT}}\approx P_{\mathrm{IT}}
$$

[eq.datacenter.cooling_load] is a steady-state approximation. It is the heat that must leave the IT
control volume, not the heat a neighbor can buy. Chillers add their own input to the condenser
stream, so condenser heat is larger than \(Q_{\mathrm{IT}}\). A liquid loop that leaves the room
exports heat before a room cooler sees it. Transients, battery discharge, and unmetered infiltration
all sit outside the approximation. Close the balance with an explicit control volume, as in [Energy
balances for processes](topic.html?id=energy-balances-process) and [First-law
thermodynamics](topic.html?id=first-law-thermo).

## Duty from flow and temperature rise

For a sensible, steady coolant, heat rate is mass flow times specific heat times temperature change
[eq.datacenter.cooling_degree]:

$$
\dot{Q}=\dot{m}c_p\Delta T
$$

[eq.datacenter.cooling_degree] assumes sensible-only fluid and steady flow. Dry air near room
temperature has \(c_p\) about 1.01 kJ/(kg·K). Liquid water is about 4.18 kJ/(kg·K). Basis: standard
property values. A glycol mix is lower than pure water and depends on concentration; use the fluid
you actually circulate.

This is the measurement that replaces the hope that electrical input equals recoverable heat. A 30
kg/s water loop with a 6 K rise carries \(30\times 4{,}180\times 6=753\ \mathrm{kW}\). The same 753
kW in air at a 12 K rise needs on the order of 60 kg/s, because the specific heat and the density
both work against you. If the flow meter and the temperature pair disagree with the IT sum by more
than instrument error, the boundary is wrong or a stream is missing. Do not "calibrate" the
disagreement away.

Temperature quality is not in this equation. Two loops can carry 753 kW, one returning at 22 °C and
one at 55 °C. Only the second is a plausible direct-exchange source for anything but the coldest
sinks. Air-cooled halls often present return air or condenser water in a band from the high teens to
the mid-thirties Celsius. Rack liquid, when the IT envelope allows it, can leave in a warmer band,
sometimes about 40–60 °C. Basis: facility practice and the DOE guide's emphasis on loop temperature,
not a thermal class you should invent. Read the equipment limit, then subtract exchanger approach.
The single-approach screen lives on the agricultural and district pages; the characterization task
is to report \(T\) and \(\Delta T\) honestly enough that the subtraction is meaningful.

Latent heat breaks the sensible formula. A coil that condenses, a cooling tower, or a refrigerant
circuit needs an enthalpy balance. Applying \(\dot{m}c_p\Delta T\) to tower water as if the tower's
ambient rejection were a sensible customer duty will invent a resource.

## Recovered heat and reused heat

The share of rejected heat that was captured is [eq.datacenter.heat_recovery_fraction]:

$$
f_{\mathrm{rec}}=\frac{Q_{\mathrm{recovered}}}{Q_{\mathrm{rejected}}}
$$

[eq.datacenter.heat_recovery_fraction] needs one metering boundary. Captured means the recovery
meter, usually at the skid or the fence. Rejected means the cooling plant's dump over the same
interval, including compressor heat if that is what the condenser meter sees.

Waste-heat utilization on the same idea is reused heat over reject heat [eq.datacenter.whue]:

$$
\mathrm{WHUE}=\frac{Q_{\mathrm{reused}}}{Q_{\mathrm{reject}}}
$$

[eq.datacenter.whue] also assumes a consistent thermal boundary. The two ratios are siblings, not
synonyms. They match only when "recovered" and "reused" are the same meter. Pipe loss, a buffer tank
that charges and does not discharge, a customer's bypass, and a heat pump's own dump all push
\(Q_{\mathrm{reused}}\) below \(Q_{\mathrm{recovered}}\). Quoting the larger fraction as energy sold
is a boundary error. Neither ratio knows whether the customer wanted the temperature you delivered.
A high WHUE at 25 °C into a greenhouse that then ran its boiler is not a success.

Report the fraction against explicit temperature, time, network, and reliability limits. An hourly
winter value near 0.5 and an annual value near 0.1 can both be correct. Annual facility heat is on
the order of IT energy plus cooling-plant input, so a 1 MW average IT load rejects on the order of
10 GWh per year before compressor heat. Basis: \(1\ \mathrm{MW}\times 8{,}760\ \mathrm{h}\). A sink
that takes a few hundred megawatt-hours of winter heat has not "used the data center's waste heat"
in any annual sense.

## Compressor heat and the stream you can actually tap

The stream a customer can tap is rarely the IT control volume. In a chilled-water plant the
condenser rejects IT heat plus the chiller's electric input, and only after the cooling-tower or
dry-cooler approach to ambient. If the room load is about \(Q_{\mathrm{IT}}\) and the chiller COP at
that hour is \(Q_{\mathrm{cold}}/W_{\mathrm{in}}\), condenser heat is
\(Q_{\mathrm{cold}}+W_{\mathrm{in}}\) when those two terms exhaust through the condenser and storage
is negligible. A COP of 4 on a 1.0 MW room load puts about 0.25 MW of compressor work into a 1.25 MW
condenser stream. Basis: steady energy balance on the chiller, not a rated performance map. That
extra quarter megawatt is real heat and a worse temperature, because it sits at condenser
conditions, not at the server exhaust.

Tapping server exhaust instead of condenser water changes both duty and temperature. Exhaust air is
near the IT heat and can be warmer than condenser water that has already been lifted and then cooled
toward the wet bulb. It is also a large volume flow, a filtration problem, and a humidity problem.
Tapping rack liquid taps \(Q_{\mathrm{IT}}\) at the warmest controlled liquid temperature the
equipment allows, before a tower throws the availability away. Characterization has to say which of
these three streams the number refers to. Mixing them is how a 1 MW hall becomes a 3 MW opportunity
on a slide.

Instrument error belongs next to the duty. On a 7 K water rise, a 0.3 K uncertainty in \(\Delta T\)
is about 4% of duty. A 5% flow-meter band stacked with that temperature band, as a simple
root-sum-square, is about 7% of \(\dot{Q}\). Basis: independent errors, screening only, not a
calibration hierarchy. An 820 kW claim is then an 820±60 kW claim. Fractions built from two such
meters carry both uncertainties. Do not publish \(f_{\mathrm{rec}}\) to three digits.

Coincidence is the other correction. Design-day IT load, design-day loop temperature, and design-day
sink demand are three hours. The resource is their overlap. A liquid loop that is allowed to run at
50 °C only when outdoor air is below 10 °C will not coincide with a network that needs 50 °C only on
the mild shoulder season if those controls were written by different people. Read the sequences.

## Match the hours, then the map

Build an hourly series of source duty and sink demand, including seasons, planned outages, and a
credible load-growth case. Space heat peaks in cold weather. Domestic hot water is flatter and
smaller. A greenhouse peaks at night in winter and can reject heat on a sunny afternoon. An organic
Rankine cycle wants the warmest, steadiest source and still faces a small work ceiling. Those
calendars are the characterization, not a paragraph under a nameplate.

Then put the sink on a map. Route length, elevation, insulation, pumping, crossings, and who owns
the pipe decide whether a thermally adequate stream is deliverable. A few hundred metres is a
different project from several kilometres at a small \(\Delta T\). Pump electricity is part of the
net, as is heat lost from the pipe. Characterize the source at the delivery point you will actually
contract, not only at the rack.

Fluid quality is part of deliverability. Clean treated water, glycol, and dirty tower water impose
different metallurgy, fouling factors, and leak consequences. An exchanger keeps the fluids apart
and adds approach, pressure drop, maintenance, and another device that can fail. Methods in [Heat
exchangers and LMTD](topic.html?id=heat-exchangers-lmtd) and
[Effectiveness–NTU](topic.html?id=effectiveness-ntu) compare that interface. Effectiveness is not
WHUE.

## What the sink must state

For each candidate, write required delivery temperature, flow, pressure, ramp rate, return
temperature, and how long an interruption is acceptable. A number for "available heat" without those
fields is not a resource estimate. Include the backup: the data center rejects to ambient when the
customer, the network, or the recovery skid is unavailable, and the customer has another heat source
when the data center is dark. IT cooling remains the primary service.

Carbon and cost use the displaced marginal fuel or heat plant, the electricity used by pumps and
heat pumps, distribution loss, and the hour the electricity was consumed. They do not use a generic
grid factor on \(P_{\mathrm{IT}}\). Keep the baseline explicit: what the customer burned before, and
what the data center did with the heat before.

## Checkable example

**Checkable example.** Two IT meters, same hour, same hall boundary, no fans included: 400 kW and
350 kW.

\[
P_{\mathrm{IT}}=400+350=750\ \mathrm{kW}
\]

[eq.datacenter.ite_load]. Storage in the servers is negligible, so \(Q_{\mathrm{IT}}\approx 750\
\mathrm{kW}\) [eq.datacenter.cooling_load]. The condenser meter, which includes chiller input, reads
980 kWh rejected in that hour.

A recovery loop carries 28 kg/s of water, \(c_p=4{,}180\ \mathrm{J/(kg\cdot K)}\), from 42 °C at the
data-center outlet to 35 °C after the fence exchanger. The sensible duty is

\[
\dot{Q}=28\times 4{,}180\times 7=820\ \mathrm{kW}
\]

[eq.datacenter.cooling_degree]. Over one hour that is 820 kWh captured at the fence.

\[
f_{\mathrm{rec}}=\frac{820}{980}=0.837
\]

[eq.datacenter.heat_recovery_fraction]. The district meter, after 1.5 km of pipe, records 740 kWh
actually taken by the network.

\[
\mathrm{WHUE}=\frac{740}{980}=0.755
\]

[eq.datacenter.whue]. The 80 kWh gap is loss and control error between capture and use. Reporting
0.84 as "heat sold" uses the wrong meter. Reporting \(750/980\) as a recovery fraction confuses IT
heat with condenser heat. The stream temperature, 42 °C leaving the hall and about 35 °C at the
fence, is the quality a 70 °C network cannot take by direct exchange. The 820 kW figure does not
change that.

If this hour repeated all year, rejected heat would be about \(980\times 8{,}760/1{,}000=8{,}580\
\mathrm{MWh}\). A customer who can take 740 kW for 2,500 hours takes 1,850 MWh, and the annual WHUE
against a flat reject would be \(1{,}850/8{,}580=0.22\). The hourly 0.76 and the annual 0.22 are
different claims. Most real sinks look more like the second number.

## Failure modes

Characterization fails in ways that still produce a tidy spreadsheet:

- Summing nested meters, so \(P_{\mathrm{IT}}\) is high and every fraction looks conservative or optimistic together.
- Setting \(Q_{\mathrm{rejected}}=P_{\mathrm{IT}}\times\Delta t\) when the condenser includes compressor work, or the reverse.
- Using \(\dot{m}c_p\Delta T\) on a condensing coil or a tower and calling the result customer duty.
- Treating \(f_{\mathrm{rec}}\) and WHUE as one KPI.
- Quoting design-day temperature as the annual temperature.
- Ignoring the hours the sink is warmer than the source, which forces the recovery valve shut and the fraction to zero.
- Forgetting pump kilowatts, so net fuel displacement is overstated.
- Letting the customer's outage remove the data center's only rejection path.
- Applying a PUE improvement target as if it measured temperature quality.

The sensible model does not apply to two-phase refrigerant, to evaporative rejection, or to a loop
whose flow is cycling faster than the meter interval. The steady IT-heat approximation does not
apply during a cold start or a large IT step until temperatures stop moving.

## Limits and links

These relations bound a resource. They do not rank a district network against a greenhouse against a
power cycle. That comparison needs the sink pages and a shared hourly boundary.

Take the bound to [Data-center heat for district
heating](topic.html?id=data-center-district-heating), [Agricultural uses for data-center waste
heat](topic.html?id=data-center-agricultural-heat-use), and [Power generation from data-center waste
heat](topic.html?id=data-center-waste-heat-power-generation). Cooling hardware that sets the
temperatures is in [Data-center cooling system design](topic.html?id=data-center-cooling-design).
Metric boundaries for PUE and water sit in [Data-center thermal loads and efficiency
metrics](topic.html?id=data-center-thermal-loads-and-metrics). System context is [Energy systems
overview](topic.html?id=energy-systems-overview) and [Reliability
overview](topic.html?id=reliability-overview).
