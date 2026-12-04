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

Cooling has to keep IT equipment inside its inlet envelope while the hall ramps, a chiller is out for maintenance, and the weather is at the design extreme. Energy, water, and a possible heat customer are real objectives, and they are subordinate to that envelope. This article answers how to size and compare cooling architectures using load, airflow or liquid \(\Delta T\), COP at a stated point, PUE, water use, tower approach, and a climate proxy — and where each of those numbers stops being a design.

The DOE Best Practices Guide for Energy-Efficient Data Center Design is the cited design context [cite.datacenter.doe-design-guide]. Treat the applicable ASHRAE thermal class as a requirement you look up for the equipment, not as a pair of temperatures invented in an article. This is a decision path, not a site design. Start from [Data-center thermal loads and efficiency metrics](topic.html?id=data-center-thermal-loads-and-metrics) and carry the result into the [cooling and heat-reuse pathway](topic.html?id=data-center-cooling-heat-reuse).

## Requirements before catalog equipment

Write the inlet condition, the allowed rate of change, the humidity or dew-point limit if the class has one, and the availability target as requirements with a verification method. Add maintenance: which components can be isolated without leaving the IT inlet, and for how long. Add growth: the load you will actually install in two years, not the ultimate white-space fantasy. Water rights, noise, and refrigerant rules are constraints with owners.

Then choose a transport. Room air, rear-door exchangers, and direct-to-chip liquid differ in rack heat flux, leak consequence, service access, and the temperature of the stream you could later reuse. Hot-aisle or cold-aisle containment reduces mixing when the seals, blanking, and floor or duct pressure stay intact. A containment drawing does not survive propped-open doors.

Installed capacity and available capacity are different. N+1 on a nameplate that cannot run at the design outdoor wet bulb is not N+1. Part-load stability matters as much as the peak: a plant that short-cycles at night will miss both efficiency and inlet control.

## IT heat is not the whole cooling load

With negligible energy storage in the equipment, IT electric power and IT heat rate are approximately the same [eq.datacenter.cooling_load]:

$$
Q_{\mathrm{IT}}\approx P_{\mathrm{IT}}
$$

[eq.datacenter.cooling_load] assumes stored energy in the IT equipment is not changing. It does not include fan heat, pump heat, lighting, envelope gain, or outdoor-air ventilation. Those terms land in the cooling plant if they enter the same room. A transient, a battery discharge, or an export of heat in a liquid loop that leaves the room before the room cooler sees it all break the approximation. Use a control volume and [First-law thermodynamics](topic.html?id=first-law-thermo) when the boundary is ambiguous.

Order of magnitude: a few kilowatts to a few tens of kilowatts per air-cooled rack; liquid-cooled racks can be higher. A 1 MW hall is a facility plant, not a collection of comfort CRAC units. Basis: metered IT practice, not a code table.

## Air rise fixes the mass flow

For steady sensible cooling, aisle air temperature rise is IT heat divided by mass flow and specific heat [eq.datacenter.delta_t_aisle]:

$$
\Delta T=\frac{P_{\mathrm{IT}}}{\dot{m}c_p}
$$

[eq.datacenter.delta_t_aisle] assumes steady sensible cooling. It uses \(P_{\mathrm{IT}}\) as the heat picked up by that air stream. Recirculation, bypass, and leakage mean the \(\Delta T\) you measure in the aisle is not the \(\Delta T\) inside the server. Dry-air \(c_p\) near room temperature is about 1.006 kJ/(kg·K). Basis: standard dry-air property, not a site measurement.

A 12 kW rack with a 12 K air rise needs \(12{,}000/(1{,}006\times 12)\approx 1.0\ \mathrm{kg/s}\), on the order of 3,000 m³/h once you divide by a density near 1.2 kg/m³. Density is outside the equation. Raising the allowed rise cuts fan flow and raises return temperature. That trade is useful for heat reuse and fatal if it pushes the inlet over the equipment limit or if containment is leaking.

The same sensible relation written as a rate is the coolant duty [eq.datacenter.cooling_degree]:

$$
\dot{Q}=\dot{m}c_p\Delta T
$$

[eq.datacenter.cooling_degree] assumes a sensible-only coolant and steady flow. Use it on air or on water when there is no condensation and no phase change in that stream. A cooling tower, a coil that is dehumidifying, or a refrigerant circuit is outside the assumption. Water's \(c_p\) is about 4.18 kJ/(kg·K), so the same duty needs much less mass flow than air and a smaller \(\Delta T\) still carries a lot of heat. That is why liquid loops are the practical way to move megawatts across a campus, and why their \(\Delta T\) still has to be measured rather than assumed.

## COP is a point, PUE is a year

Cooling coefficient of performance at a stated operating point is cooling rate over work input [eq.datacenter.cop_cooling]:

$$
\mathrm{COP}=\frac{Q_{\mathrm{cold}}}{W_{\mathrm{in}}}
$$

[eq.datacenter.cop_cooling] is defined at that operating point. A catalog COP at standard condenser and evaporator temperatures is not the COP at your summer wet bulb and your part-load lift. Chiller COP values of roughly 3–6 are common for mechanical cooling at ordinary data-center lifts; economizer hours can look much better because the compressor is off. Basis: typical vapor-compression practice, not a guarantee for a named machine. Fan and pump power may sit inside \(W_{\mathrm{in}}\) or outside it. Say which.

Power usage effectiveness is an energy ratio over a matching interval and boundary [eq.datacenter.pue]:

$$
\mathrm{PUE}=\frac{E_{\mathrm{facility}}}{E_{\mathrm{IT}}}
$$

[eq.datacenter.pue] assumes facility energy and IT energy share the same period and the same boundary definition. It is not a COP, not a compute-efficiency metric, and not a heat-reuse metric. A plant with COP 4 at the peak can still post a poor annual PUE if the IT load is low, the fans run flat out, or the boundary sneaks in an office wing. Report load, climate, and what "facility" includes beside the number. Good modern facilities are often discussed around 1.1–1.5; older rooms are higher. Basis: published fleet ranges, strongly dependent on climate and IT utilization. Do not treat a PUE target as a substitute for the inlet requirement.

## Water, towers, and approach

Water usage effectiveness is site water volume over IT energy [eq.datacenter.wue]:

$$
\mathrm{WUE}=\frac{V_{\mathrm{water}}}{E_{\mathrm{IT}}}
$$

[eq.datacenter.wue] needs a declared metering boundary. The SI unit is m³/J, which is an awkward number; operators often quote litres per kilowatt-hour. Evaporative heat rejection commonly lands on the order of 1–2 L/kWh of IT energy when the tower is doing the work, and near zero site water when rejection is dry — at the cost of fan power and a hotter condenser when the dry bulb is high. Basis: order-of-magnitude plant practice, climate dependent. Source water, cycles of concentration, and blowdown all belong in the boundary statement. Off-site water embedded in electricity is a different metric; do not mix it into this WUE without saying so.

Cooling-tower approach is cold-water supply minus ambient wet bulb [eq.datacenter.cooling_tower_approach]:

$$
\Delta T_{\mathrm{app}}=T_{\mathrm{cws}}-T_{\mathrm{wb}}
$$

[eq.datacenter.cooling_tower_approach] is defined at a tower operating point. Selected approaches are often about 3–7 K. A tighter approach is a larger fill and fan for the same range. Basis: ordinary tower selection practice. The tower cannot supply water at the wet bulb; approach is how far above it you agreed to live. On a design wet-bulb day the chilled-water or condenser-water reset you hoped to use for efficiency may be unavailable. Dry coolers are limited by dry bulb instead, so the same hour can favor a tower or a dry cooler depending on humidity.

## A climate integral is only a proxy

A cooling-degree style integral above one base temperature is [eq.datacenter.cooling_degree_days_idea]:

$$
CDD=\int\max(T-T_{\mathrm{base}},0)\,dt
$$

[eq.datacenter.cooling_degree_days_idea] assumes a single base temperature. The record's unit is kelvin-seconds. Weather services often publish degree-days. One degree-day at a 1 K base difference held for a day is 86,400 K·s. Keep the conversion visible or the integral will look "small" or "huge" for no physical reason.

The proxy is useful for comparing climates and for a first economizer-hour estimate. It fails when free cooling depends on wet bulb, enthalpy, or wind-blown debris season rather than one dry-bulb base, and when the plant's lift changes with a condenser reset. Air-side economizers add filtration, humidity, and contamination questions. Water-side economizers add heat-exchanger approach and tower water quality. Both are control sequences, not checkboxes.

Thermal storage shifts production toward cheaper or cooler hours. It adds a charge temperature, a discharge rate, standby loss, and a control failure mode in which the tank is empty at the peak you stored it for. Size the mechanical plant for the peak that remains after storage, and for the case where storage is out of service.

## Architectures side by side

| Architecture | Temperature quality of the recoverable stream | Site water | Main design burden |
|---|---|---|---|
| Open aisle, air | Return mixed with bypass; often the coolest, least stable reuse source | Set by the heat-rejection plant | Air management discipline |
| Contained aisle | Warmer, more repeatable return air | Same | Seals, blanking, pressure |
| Rear-door or in-row liquid-to-air | Captures rack heat at a modest water temperature | Secondary loop plus plant | Service clearances, valves |
| Direct-to-chip liquid | Warmest practical coolant if the IT limit allows, sometimes ~40–60 °C | Secondary loop | Leaks, materials, vendor envelope |
| Evaporative tower | Condenser water a few kelvin above wet bulb | On the order of 1–2 L/kWh IT when evaporation does the work | Approach, treatment, plume |
| Dry rejection | Limited by dry bulb; reuse temperature suffers in hot weather | Low on site | Heat-exchanger area, fan power |

The 40–60 °C band is facility practice where liquid cooling is allowed to run warm, not a universal setpoint. Rate every liquid-to-liquid or liquid-to-air interface with [Heat exchangers and LMTD](topic.html?id=heat-exchangers-lmtd) and [Effectiveness–NTU](topic.html?id=effectiveness-ntu). Exchanger effectiveness is not annual useful heat.

## Redundancy and the load you actually run

Count capacity in the configuration that remains after a failure or a maintenance lockout. If four chillers are installed and one is the spare, the design peak has to sit inside the three that remain, at the design outdoor condition, with fouled tubes at end of interval if that is your maintenance assumption. Shared headers, a single makeup line, and a controls server that stages all four are single points even when the chillers are N+1.

Part load is the other design point. Night and early-life halls often run far below the ultimate megawatt. Minimum stage size, valve authority, and tower fan minimums decide whether the plant holds a stable supply temperature or cycles. Cycling spends the redundancy you thought you had, because a failed start at the bottom of the cycle is a real outage. Write both the peak-with-one-unit-out case and a low-load case into the verification plan.

Diversity is an assumption about coincident rack power. A training job that synchronizes every accelerator removes the diversity factor the day you most need it. Size the aisle and the plant for the coincident peak you are willing to defend, and state the diversity number next to it so a later fit-out cannot silently consume it.

## Controls, evidence, and the reuse tap

Controls coordinate flow, supply temperature, staging, economizer changeover, storage, alarms, and failover. Define the safe fallback: on sensor failure or network loss, the plant should hold a conservative inlet, not chase a reuse setpoint. Sensor placement has to see the zones that can violate the envelope. A single return sensor downstream of a mix does not represent the hot rack.

Monitor IT power, facility power, inlet and return temperatures, humidity where the class cares, flow, pressure, valve and fan or pump state, water, and alarms at a rate that shows transients. Annual averages hide a ten-minute inlet excursion. Verification should put the plant through peak, part load, maintenance, and a component failure. Operating data then replaces the design diversity assumption.

The cooling return is the heat-reuse interface. A warmer return improves the chance that someone can use it, and it is limited by the IT envelope, exchanger approach, flow, season, and the customer's demand. Do not raise return temperature to decorate a PUE or a reuse slide if the inlet margin disappears. Assess the coupled system. Metering and bypass so that a failed customer cannot take the cooling plant with them are part of cooling design, not a later commercial add-on.

## Checkable example

**Checkable example.** A hall is steady at \(P_{\mathrm{IT}}=1.20\ \mathrm{MW}\). Storage in the IT equipment is negligible, so \(Q_{\mathrm{IT}}\approx 1.20\ \mathrm{MW}\) [eq.datacenter.cooling_load]. Fans and pumps inside the room add 0.20 MW. The chiller therefore sees \(Q_{\mathrm{cold}}=1.40\ \mathrm{MW}\). At this outdoor condition the compressor and its immediate auxiliaries draw \(W_{\mathrm{in}}=0.35\ \mathrm{MW}\).

\[
\mathrm{COP}=\frac{1.40}{0.35}=4.0
\]

That COP is [eq.datacenter.cop_cooling] at this point only.

Supply air is designed for a 12 K rise on the IT heat alone, with \(c_p=1{,}006\ \mathrm{J/(kg\cdot K)}\).

\[
\dot{m}=\frac{1.20\times 10^6}{1{,}006\times 12}=99.4\ \mathrm{kg/s}
\]

If containment leaks and the measured air stream is only 80 kg/s, [eq.datacenter.delta_t_aisle] gives \(\Delta T=1.20\times 10^6/(80\times 1{,}006)=14.9\ \mathrm{K}\). The extra 3 K is a hotter return and a tighter inlet margin, not free efficiency.

On the chilled-water side, 40 kg/s with an 8 K rise and \(c_p=4{,}180\ \mathrm{J/(kg\cdot K)}\) carries \(\dot{Q}=40\times 4{,}180\times 8=1.34\ \mathrm{MW}\) [eq.datacenter.cooling_degree]. That matches the chiller duty within the fan heat that never entered the water. It is not a PUE.

Over a flat year, \(E_{\mathrm{IT}}=1.20\ \mathrm{MW}\times 8{,}760\ \mathrm{h}=10.51\ \mathrm{GWh}\). Metered facility energy is 14.20 GWh.

\[
\mathrm{PUE}=\frac{14.20}{10.51}=1.35
\]

[eq.datacenter.pue]. Site water is 15,000 m³. IT energy is \(1.20\times 8{,}760=1.0512\times 10^7\ \mathrm{kWh}\), so the practical statement is \(1.50\times 10^7\ \mathrm{L}/1.0512\times 10^7\ \mathrm{kWh}=1.43\ \mathrm{L/kWh}\). The same boundary in SI units is \(E_{\mathrm{IT}}=1.20\times 10^6\times 8{,}760\times 3{,}600=3.784\times 10^{13}\ \mathrm{J}\) and \(\mathrm{WUE}=15{,}000/3.784\times 10^{13}=3.96\times 10^{-10}\ \mathrm{m^3/J}\) [eq.datacenter.wue].

Wet bulb on the design hour is 23 °C and cold-water supply is 28 °C, so approach is 5 K [eq.datacenter.cooling_tower_approach]. A day that sits 12 K above a 15 °C base for 12 hours contributes \(12\times 12=144\ \mathrm{K\cdot h}=5.18\times 10^5\ \mathrm{K\cdot s}\) to [eq.datacenter.cooling_degree_days_idea], equal to 6 degree-days. That day does not by itself size the chiller; the design wet bulb does.

## Failure modes

The relations fail in specific, ordinary ways:

- \(Q_{\mathrm{IT}}\approx P_{\mathrm{IT}}\) while a liquid loop is exporting heat past the room unit, or while the room air is still warming up.
- COP quoted from a catalog point used as the annual energy model.
- PUE optimized by moving meters, or by idling IT, without a cooler inlet.
- Sensible \(\dot{m}c_p\Delta T\) applied to a dehumidifying coil or a tower.
- WUE compared across sites that count makeup differently, or that include or exclude blowdown.
- Approach forgotten on the design wet-bulb hour, so condenser reset is impossible exactly when the load is worst.
- One-base CDD used to claim economizer hours in a humid climate where wet bulb never allows them.
- Containment \(\Delta T\) used as a server \(\Delta T\).
- Reuse setpoint allowed to command the only heat-rejection path.

Redundancy that exists only on a one-line diagram fails when the spare shares a strainer, a transformer, or a controls network with the duty machine. Part-load operation fails when the minimum chiller stage is larger than the night load and the plant cycles the inlet outside its band.

## Limits and links

None of these equations selects a refrigerant, a filtration class, or a legal water discharge. COP and approach move with weather and load. PUE and WUE move with the boundary. The degree-day integral is a climate sketch.

Load accounting sits in [Data-center thermal loads and efficiency metrics](topic.html?id=data-center-thermal-loads-and-metrics). How a warmer return becomes a customer problem is in [Characterizing data-center waste heat](topic.html?id=data-center-waste-heat-characterization) and the [cooling and heat-reuse pathway](topic.html?id=data-center-cooling-heat-reuse). Interface discipline is in [Requirements and interfaces](topic.html?id=requirements-interfaces), plant behavior under fault in [Reliability overview](topic.html?id=reliability-overview), and evidence in [Verification and validation](topic.html?id=verification-validation).
