---
id: data-center-agricultural-heat-use
title: Agricultural uses for data-center waste heat
domain: Data Centers
status: outline
blurb: Evaluate greenhouse, aquaculture, and agricultural process loads as candidate
  heat sinks with realistic temperature, timing, quality, and operational constraints.
tags:
- data-centers
- agriculture
- greenhouse
- aquaculture
- waste-heat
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
- cite.datacenter.heatreuse-pennstate-greenhouse
- cite.datacenter.heatreuse-usda-aquaculture
equations:
- eq.datacenter.heat_recovery_fraction
- eq.datacenter.exergy_heat
- eq.datacenter.ite_load
- eq.datacenter.reuse_temp
---

# Agricultural uses for data-center waste heat

Greenhouses, recirculating aquaculture, and some agricultural processing operations can take low-grade heat. Whether they should take a particular data center's heat is a matching problem: source temperature after the exchanger, hourly duty, water quality, distance, and the farm's own production calendar. This article answers how to screen those sinks without treating "waste heat" as a crop input that is automatically useful.

A data center's IT load, the heat the cooling plant rejects, and the temperature a greenhouse can actually receive are three different quantities. Agricultural operations also have crop- or species-specific environments and their own biosecurity and maintenance duties. Co-location has to serve those duties. Penn State Extension discusses greenhouse production and energy management [cite.datacenter.heatreuse-pennstate-greenhouse]. USDA aquaculture feasibility material describes the need to manage water temperature for production [cite.datacenter.heatreuse-usda-aquaculture]. The DOE/FEMP data-center guide is the source-side design context [cite.datacenter.doe-design-guide].

## IT load is an electrical sum

The IT equipment load on a declared metering boundary is the sum of the device powers inside that boundary [eq.datacenter.ite_load]:

$$
P_{\mathrm{IT}}=\sum_i P_i
$$

[eq.datacenter.ite_load] assumes one consistent IT boundary. A row PDU total and the sum of the server meters in that row are the same quantity only when they cover the same equipment and the same hour. Fans, pumps, chillers, and lighting sit outside this sum. They still add heat somewhere, and they still draw electricity, but they are not \(P_i\) in the IT sum.

Order of magnitude: a single air-cooled rack is often a few kilowatts to a few tens of kilowatts; a liquid-cooled accelerator rack can be higher. A hall of a few hundred racks is then hundreds of kilowatts to a few megawatts of \(P_{\mathrm{IT}}\). Basis: nameplate and metered practice, not a design code. That electrical sum is the starting inventory. It is not the greenhouse's heating bill.

## Supply temperature after one approach

Usable supply temperature in the single-approach model is reject temperature minus the exchanger drop [eq.datacenter.reuse_temp]:

$$
T_{\mathrm{supply}}=T_{\mathrm{reject}}-\Delta T_{\mathrm{hx}}
$$

[eq.datacenter.reuse_temp] assumes one approach \(\Delta T_{\mathrm{hx}}\). It does not solve a pinch problem, a fouled plate pack, or an unbalanced flow. It is a screening subtraction: if the farm needs 40 °C water and the model already delivers 28 °C, direct exchange has failed before pipe losses.

Temperature quality is the part farms actually feel. Air-cooled facilities often present condenser or dry-cooler water only a few kelvin to a few tens of kelvin above the ambient sink. Liquid loops that pick heat up at the rack can leave warmer, sometimes on the order of 40–60 °C when the IT equipment allows it. Basis: facility practice and the DOE guide's emphasis on warmer cooling loops for reuse, not an ASHRAE class limit. Read the applicable equipment envelope for the site; do not invent one.

A heat pump can lift \(T_{\mathrm{supply}}\) to a coil or a wash temperature. Its electrical input belongs inside the farm-plus-facility balance. The approach equation does not include that lift.

## Heat quantity versus work potential

Ideal work potential of heat rejected at one uniform temperature, relative to ambient, is the Carnot factor [eq.datacenter.exergy_heat]:

$$
\eta_{\mathrm{C}}=1-\frac{T_0}{T_h}
$$

[eq.datacenter.exergy_heat] assumes the heat is rejected at a uniform \(T_h\). Both temperatures are absolute. For a 30–40 °C loop and a winter ambient near 0–10 °C, \(\eta_{\mathrm{C}}\) is on the order of 0.07–0.15. Most of the energy is still heat, which is what a greenhouse wants. The factor is not a heat-pump COP, and it is not the fraction of IT power that can be captured. Using it as either number will overstate electricity and understate a legitimate heating use.

The same factor also explains why a power cycle is a weak competitor for this sink: the work ceiling is a small slice of \(Q\), while a crop can use a large slice of \(Q\) if the temperature matches. See [Power generation from data-center waste heat](topic.html?id=data-center-waste-heat-power-generation).

## Recovery fraction on one meter pair

The recovered share of rejected heat is [eq.datacenter.heat_recovery_fraction]:

$$
f_{\mathrm{rec}}=\frac{Q_{\mathrm{recovered}}}{Q_{\mathrm{rejected}}}
$$

[eq.datacenter.heat_recovery_fraction] assumes one consistent metering boundary. \(Q_{\mathrm{recovered}}\) is heat that crossed into the reuse stream. \(Q_{\mathrm{rejected}}\) is the heat the cooling plant dumped in the same interval. They are energies (or average rates over the same interval), not IT power. If the condenser rejects compressor work as well as IT heat, \(Q_{\mathrm{rejected}}\) is larger than \(P_{\mathrm{IT}}\times\Delta t\). If the greenhouse meter is downstream of a long, poorly insulated pipe, recovered heat at the farm is smaller than recovered heat at the data-center fence.

Annual \(f_{\mathrm{rec}}\) is usually much smaller than the hourly value during a cold night. A farm that needs heat for a few thousand hours does not absorb a data center that rejects heat all year.

## Three sinks, three requirements

| Sink | What the heat is for | Temperature band (screening) | What usually limits it |
|---|---|---|---|
| Greenhouse air heat | Hold canopy air on cold, low-sun hours | Coil water often well above air setpoint; many crops live in the mid-teens °C at night | Solar gain, ventilation, humidity, crop stage, glazing losses |
| Root-zone / bench heat | Warm the root volume with a lower water temperature | Often useful below air-coil temperatures | Floor area, tube spacing, crop sensitivity |
| Recirculating aquaculture | Hold culture-water temperature | Warm-water species often ~25–30 °C; salmonids often ~10–16 °C | Species, stocking, water quality, biosecurity |
| Wash, dry, or similar process | A unit operation with its own setpoint | Set by the process, not by the data center | Seasonal throughput, sanitation, product spec |

Bands above are order-of-magnitude production practice from greenhouse energy guidance and aquaculture temperature management, not permits and not interchangeable setpoints [cite.datacenter.heatreuse-pennstate-greenhouse] [cite.datacenter.heatreuse-usda-aquaculture]. A tilapia system and a lettuce greenhouse do not share a design temperature just because both are "agriculture."

Peak greenhouse heating in a temperate climate is often on the order of 100–250 W per square metre of floor in a design-cold hour. Basis: screening values used in horticultural energy work, before a real envelope calculation. A 2,000 m² house at 150 W/m² is a 300 kW peak. That peak lasts hours, not the year. Ventilation, lighting, and humidity control stay as electrical and agronomic loads; waste heat does not replace them.

Aquaculture targets depend on species and on the production system. Water quality, dissolved oxygen, and circulation have to stay inside the farmer's limits while temperature is being held. Process heat for washing or drying fits only when the process schedule and the data-center schedule overlap.

## Envelope load versus nameplate heat

A greenhouse peak is an envelope calculation, not a fraction of \(P_{\mathrm{IT}}\). For a screening conduction load, multiply glazing area by a U-value and by indoor-minus-outdoor temperature. Double poly and single glass often sit on the order of 3–6 W/(m²·K); a thermal screen lowers the night value. Basis: ordinary glazing U-values used before a vendor envelope model, not a code compliance run.

A 2,000 m² house with about 3,000 m² of exposed cover, \(U=4\ \mathrm{W/(m^2\cdot K)}\), and a 21 K night difference (16 °C inside, −5 °C outside) conducts about \(3{,}000\times 4\times 21=252\ \mathrm{kW}\) before infiltration. Divided by floor area that is about 126 W/m², inside the 100–250 W/m² band above. Solar gain, lights, and transpiration move the net heater duty; on a bright day the heater can be off while the data center is still rejecting heat. Infiltration and wind can push the night duty the other way. The reuse plant has to be sized on the net heater call, hour by hour.

Aquaculture splits into a pull-up and a hold. Sensible energy to warm a volume is mass times specific heat times the temperature rise. A 100 m³ tank is about \(10^5\ \mathrm{kg}\) of water. Raising it 2 K takes about \(10^5\times 4{,}180\times 2=836\ \mathrm{MJ}\), or roughly 230 kW if you insist on doing it in one hour. Basis: liquid water near 4.18 kJ/(kg·K). After the tank is at setpoint, the continuous load collapses to makeup water, tank loss, and building loss, often far below the pull-up. A design that treats the pull-up as an 8,760-hour sink will claim a customer that exists for an afternoon.

Storage changes the match only inside its own limits. A hot-water tank stores \(m c_p \Delta T\). The same 100 m³, used over a 15 K band, holds about 6.3 GJ, which is 1.7 MWh — a few hours of a 300 kW peak, not a season. Stratification, standby loss, and the temperature the tank can actually accept from a 29 °C supply all cut that number. A tank cannot store heat above the temperature the source can deliver.

## Distance, water, and the secondary loop

Pipe length, insulation, pump head, and elevation sit between \(T_{\mathrm{reject}}\) and the plant canopy. A few hundred metres of buried pipe can be a reasonable transport for hundreds of kilowatts. Several kilometres at a small \(\Delta T\) burns the temperature advantage in pumping and in loss. Land access, easements, and a place for exchangers, buffers, and backup boilers are part of the thermal design.

Keep data-center coolant on its own side of an exchanger unless a reviewed design has established another boundary. Glycol, biocides, and corrosion inhibitors do not belong in irrigation, soil, or stocked tanks. Greenhouse air is humid; condensation on cool pipes and corrosion on warm ones are maintenance items, not surprises. Aquaculture interfaces need a stated barrier so that a leak cannot move chemistry into a stocked volume.

Apply [Heat exchangers and LMTD](topic.html?id=heat-exchangers-lmtd) and [Effectiveness–NTU](topic.html?id=effectiveness-ntu) at the fence. The single-approach subtraction is only the screen that tells you whether that rating exercise is worth opening.

Humidity is part of the greenhouse load and is easy to get wrong when the only goal is to dump heat. A warm coil that runs while vents are open can raise fuel-equivalent delivery on the meter and still fail the crop if relative humidity drives disease. Dehumidification by ventilation throws the recovered heat back outdoors. Root-zone heat usually interferes less with that ventilation strategy than a hot air coil does, which is one reason a lower \(T_{\mathrm{supply}}\) can still be the better match.

Pumping power should be estimated before the pipe is romanticized. Water near 4.18 kJ/(kg·K) carries about 4.2 kW per (kg/s) per kelvin. A 200 kW delivery across a 6 K farm-side rise needs on the order of 8 kg/s. A long route at that flow is a pump selection, a trench, and a leak plan, not a footnote on the IT sum.

## The farm remains the operator of the crop

Service temperature, flow, season, curtailment, outage notice, backup heat, and maintenance windows are operating requirements, agreed with the producer. A data-center maintenance window in January is a crop event if the greenhouse has no other heat. A greenhouse venting surplus heat on a sunny March afternoon is a cooling event if the data center had been counting on the farm as its only sink.

IT cooling stays independent. Bypass or heat rejection to ambient has to work when the farm is fallow, cleaning tanks, or simply not buying heat. Backup heat on the farm has to work when the data center is off or when the reuse skid is down. Food, animal-health, water, and discharge rules are local; this article does not list them.

The sink is also an agricultural business: floor area, water rights, labor, market, and zoning can bind before the heat exchanger does. A partnership needs an owner for the pipe, a meter both sides trust, and an exit path. Measure delivered heat, backup fuel, and auxiliary electricity against the farm's previous bill. State the weather year and the crop mix used in that comparison.

## What to meter before anyone claims a fraction

Log the same interval on both sides of the fence: IT power by the boundary you named in the sum, condenser or dry-cooler heat, farm-side heat, supply and return temperatures, flow, and pump or heat-pump electricity. An hourly table for a winter month and a summer month is more informative than a single annual \(f_{\mathrm{rec}}\). Missing hours, estimated flows, and a boiler that ran unmetered all belong in the uncertainty statement.

Reconcile the farm meter with fuel displaced, not with IT energy. If the greenhouse used to burn 400 MWh of fuel and now burns 150 MWh while the data-center meter says 300 MWh delivered, the difference is loss, control overlap, or a change in the crop — not a rounding error to ignore. Carbon and cost follow the displaced fuel and the electricity used to move or lift the heat, on a stated grid factor. They do not follow \(P_{\mathrm{IT}}\).

Controls have to prefer IT cooling. A valve that closes the ambient rejection path whenever the farm valve is open will eventually overheat a rack because the canopy did not need heat. The safe default is ambient rejection, with reuse as a parallel customer that can be shed.

## Checkable example

**Checkable example.** Three IT meters on one hall boundary read 220 kW, 180 kW, and 100 kW for the same hour. No CRAH fans are in those meters.

\[
P_{\mathrm{IT}}=220+180+100=500\ \mathrm{kW}
\]

That is [eq.datacenter.ite_load]. Over the same hour the condenser-water meter, which includes chiller input, records 620 kWh rejected, and the greenhouse-side meter records 190 kWh delivered.

\[
f_{\mathrm{rec}}=\frac{190}{620}=0.306
\]

That is [eq.datacenter.heat_recovery_fraction]. About 31% of rejected heat was captured in that hour, not 100% of the 500 kW IT sum.

Reject water is at 34 °C and the screening approach is 5 K.

\[
T_{\mathrm{supply}}=34-5=29\ ^\circ\mathrm{C}
\]

That is [eq.datacenter.reuse_temp]. Winter ambient for the Carnot factor is \(T_0=275\ \mathrm{K}\) and \(T_h=307\ \mathrm{K}\).

\[
\eta_{\mathrm{C}}=1-\frac{275}{307}=0.104
\]

That is [eq.datacenter.exergy_heat]. Ideal work potential is about 10% of the heat if the stream were truly uniform at 307 K. The crop does not need that work. It needs temperature. At 29 °C, a root-zone loop or a warm-water preheat can be credible; a 45 °C air coil is not, unless a heat pump is added and its electricity is counted.

Peak house load at 2,000 m² and 150 W/m² is 300 kW, so this hour's 190 kW covers part of the peak. If the house averages 120 kW for 2,500 heating hours, annual demand is 300 MWh. The condenser at a flat 620 kW rejects about \(620\times 8{,}760/1{,}000=5{,}430\ \mathrm{MWh}\) in a year. Annual recovery against that demand is \(300/5{,}430\approx 0.055\) if the farm takes its whole heating need from the data center and nothing else. The hourly fraction 0.31 and the annual fraction 0.06 are both real; they answer different questions.

## Failure modes

The model fails in predictable ways:

- One \(\Delta T_{\mathrm{hx}}\) hides a pinch when the farm return is already close to \(T_{\mathrm{reject}}\), or when a plate pack is fouled.
- \(\eta_{\mathrm{C}}\) is read as recoverable heat, or as the COP of the heat pump that was never modeled.
- \(P_{\mathrm{IT}}\) is double-counted (rack meters plus the PDU that feeds them) or is used as \(Q_{\mathrm{rejected}}\).
- The farm's backup boiler is omitted, so a January outage is invisible in the annual energy claim.
- Coolant chemistry crosses into irrigation or culture water.
- The data center has no ambient rejection path and trips when the greenhouse vents or the tanks are emptied.
- A crop change, a fallow season, or a biosecurity shutdown removes the sink that the annual \(f_{\mathrm{rec}}\) assumed.
- Pump energy on a long, small-\(\Delta T\) line exceeds the fuel the farm used to burn.

Direct exchange is the wrong tool when \(T_{\mathrm{supply}}\) cannot meet the process after real approach, pipe loss, and control band. A heat pump is the wrong tool when the electricity and the refrigerant plant cost more than the fuel displaced, or when the lift pushes the machine outside its envelope. Neither tool fixes a missing customer.

The uniform-temperature Carnot factor also fails when the loop glides across a wide \(\Delta T\), because no single \(T_h\) describes the stream. Quote the factor at the temperature where heat actually leaves the recovery exchanger, and show the ambient you used. A summer afternoon with \(T_0\) near \(T_h\) drives \(\eta_{\mathrm{C}}\) toward zero and, more importantly, drives greenhouse demand toward zero at the same time.

## Limits and links

Screening temperatures and watts per square metre move with crop, climate, glazing, and species. The four equations above are boundary statements: sum the IT meters you named, subtract one approach, divide two heat meters, and compute a Carnot factor at one source temperature. They do not size a greenhouse, a biofilter, or a heat pump.

Characterise the source first in [Characterizing data-center waste heat](topic.html?id=data-center-waste-heat-characterization). Compare this sink with [Data-center heat for district heating](topic.html?id=data-center-district-heating) and [Power generation from data-center waste heat](topic.html?id=data-center-waste-heat-power-generation) on the same hours and the same meter boundary. Facility context is in [Data-center cooling system design](topic.html?id=data-center-cooling-design) and [Energy systems overview](topic.html?id=energy-systems-overview).
