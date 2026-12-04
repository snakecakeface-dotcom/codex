---
id: affinity-laws
title: Pump affinity laws
domain: Mechanical
status: outline
blurb: Scale a pump's flow, head, and power between similar operating conditions.
tags:
- pumps
- similarity
methodologies:
- dimensional-analysis
requires:
- pump-curves
- dimensional-analysis
equations:
- eq.mechanical.pump_affinity
- eq.mechanical.affinity_head
- eq.mechanical.affinity_power
- eq.fluids.pump_affinity_flow
- eq.fluids.affinity_diameter
citations:
- cite.mechchem-doe-pumps
---

# Pump affinity laws

Affinity laws answer a scaling question: if a centrifugal pump's speed or impeller diameter changes, how do flow, head, and shaft power move at a **corresponding point** on the characteristic. They do not invent a pump curve from geometry, and they do not locate the flow the piping will actually accept. Use them to transform a known test or catalogue curve, then intersect that new curve with the system.

The combined speed statement is

$$
\frac{Q_2}{Q_1}=\frac{N_2}{N_1},\quad\frac{H_2}{H_1}=\left(\frac{N_2}{N_1}\right)^2,\quad\frac{P_2}{P_1}=\left(\frac{N_2}{N_1}\right)^3
$$

[eq.mechanical.pump_affinity] assumes the same geometry and operating regime, similar fluid and efficiency (efficiency change neglected), and ratios taken at corresponding points. \(Q\) is volumetric flow, \(H\) is head, \(P\) is shaft power, and \(N\) is rotational speed. The same ratio must be used in every term: 1800 rpm over 1500 rpm is 1.2 whether speed is stored in rpm or in revolutions per second.

## What “corresponding point” means

A pump curve is a set of points, not one duty. Affinity maps point A at speed 1 onto point A′ at speed 2. The best-efficiency flow scales with speed; the shutoff head scales with speed squared; a point halfway along the curve maps to the halfway point on the new curve, in the similarity sense, only if efficiency and Reynolds-number effects stay comparable.

The separate records are the same speed rules written one variable at a time. Flow scales in direct proportion to speed [eq.fluids.pump_affinity_flow]. Head scales with the square of the speed ratio [eq.mechanical.affinity_head]. Shaft power scales with the cube, and that power record additionally assumes the same fluid density [eq.mechanical.affinity_power]. If the liquid changes from water to a denser brine, the head in metres of fluid can still follow the speed square while shaft power must be recomputed with the new density. Head in metres is energy per unit weight; pressure rise is \(\rho g H\), so a density change shows up in pressure and power even when the head curve in metres is unchanged.

## Speed ratio table

The table uses a cold-water pump whose known point is \(Q_1 = 40\,\mathrm{L/s}\), \(H_1 = 18\,\mathrm{m}\), \(P_1 = 15\,\mathrm{kW}\) at \(N_1 = 1500\,\mathrm{rpm}\). Ratios follow [eq.mechanical.pump_affinity] with efficiency held fixed. These are corresponding-point estimates, not the new duty on a fixed pipe.

| Speed ratio \(N_2/N_1\) | Example \(N_2\) | \(Q_2\) | \(H_2\) | \(P_2\) | What to check |
|---|---|---|---|---|---|
| 0.70 | 1050 rpm | 28 L/s | 8.8 m | 5.1 kW | Low-speed recirculation, bearing lubrication, motor cooling on a VFD |
| 0.80 | 1200 rpm | 32 L/s | 11.5 m | 7.7 kW | Still often inside a normal VFD band for a clean-water pump |
| 1.00 | 1500 rpm | 40 L/s | 18 m | 15 kW | Reference test or catalogue point |
| 1.20 | 1800 rpm | 48 L/s | 25.9 m | 25.9 kW | Motor service factor, coupling, seal PV, NPSH margin |
| 1.50 | 2250 rpm | 60 L/s | 40.5 m | 50.6 kW | Usually outside “small trim” territory; confirm mechanical limits |

A 20% speed increase is a 73% power increase (\(1.2^3 = 1.728\)). The flow increase looks modest on a process sheet. The motor and the switchgear see the cube.

Typical screening band, not a code limit: many plant VFDs on centrifugal water pumps are discussed in the range of about 70–100% of rated speed, with 50 Hz machines commonly nameplated near 1450 or 2950 rpm and 60 Hz machines near 1750 or 3550 rpm. Below roughly 50–60% speed, hydraulic similarity, seal flush, and motor cooling are worth a vendor check even if the algebra still returns a number. Overspeed above nameplate is a mechanical design question (impeller stress scales with speed squared) before it is a hydraulics question.

## Diameter change is a different similarity

At the **same** rotational speed, flow at corresponding points scales with the cube of impeller diameter:

$$
\frac{Q_2}{Q_1}=\left(\frac{D_2}{D_1}\right)^{3}
$$

[eq.fluids.affinity_diameter] assumes geometric similarity and fixed speed. A cut from 250 mm to 225 mm is a diameter ratio of 0.90 and a flow ratio of \(0.90^3 = 0.729\). The 40 L/s corresponding point becomes about 29.2 L/s. That is the mapped curve point, not yet the flow the system will run.

Head and power also move when an impeller is trimmed, but this topic's stored diameter equation covers flow only. Do not borrow the speed-squared head rule and silently replace \(N\) with \(D\) unless the manufacturer’s similarity statement says to. A trim also changes blade outlet angle relative to the casing, the gap at the cutwater, and often the efficiency. Vendor correction curves beat an unqualified cube law once the trim is more than a light cut. A common workshop guideline is to treat trims larger than about 10–20% of full diameter as geometry changes that need a new test or a vendor curve. That range is practice, not a derivation from [eq.fluids.affinity_diameter].

## The system still chooses the duty

Piping imposes its own head: static lift plus friction and fittings that rise with flow. After the pump curve is scaled, the operating point is the intersection of that new curve with the unchanged system curve, as described in [Pump curves & operating point](topic.html?id=pump-curves).

Two traps show up in reviews:

- Scaling the old operating point by the speed ratio and calling the result the new flow. That is correct only when the system curve passes through both the old and the new corresponding points. A pure static lift (level transfer with negligible friction) does not. A friction-dominated turbulent system, head proportional to \(Q^2\), often stays near similarity, so the intersection does move close to the affinity prediction. Most plant lines sit between those limits.
- Holding the old throttle valve fixed in the model while the operator will reopen it. The valve is part of the system curve. Affinity moves the pump; the valve moves the system.

Mass flow is \(\rho Q\). For cold water near 998 kg/m³, 48 L/s is about 48 kg/s. For a hot condensate near 960 kg/m³ the same volumetric curve delivers less mass. Affinity on \(Q\) does not know that the process asked for kilograms.

## Viscosity, gas, and wear

The stored laws assume the fluid and the efficiency stay sufficiently similar. Four departures are routine:

1. **Viscosity.** Oils and syrups add disk friction and shift the best-efficiency flow. A water test scaled by affinity to a 200 cSt liquid will overstate head and understate power. Use a viscous correction method or a test on the real liquid.
2. **Entrained gas.** A few volume percent of air can collapse the head curve. Speed laws do not restore a gas-locked impeller.
3. **NPSH.** Required NPSH tends to rise as speed and flow rise. A speed increase that the motor can accept can still cavitate. Compare available NPSH at the new flow with the vendor NPSHr at the new speed.
4. **Wear and clearances.** A worn wear ring increases internal recirculation. Affinity scales the pump you tested, not a catalog curve from a new impeller after years of slurry service.

Efficiency was neglected in [eq.mechanical.pump_affinity]. On a real VFD move of 10–15% speed, efficiency at the corresponding point often changes by only a few points for a well-matched water pump, so the cube law is a fair screen. Across a 2:1 speed change, or onto a different diameter family, quote power from the efficiency contours on the new curve.

## Checkable example

**Checkable example.** A single-stage centrifugal pump was tested on cold water at 1500 rpm. At the rated corresponding point it delivers 40 L/s at 18 m with 15 kW shaft power. Estimate the corresponding point at 1800 rpm.

Speed ratio \(N_2/N_1 = 1800/1500 = 1.20\).

- Flow: \(Q_2 = 40 \times 1.20 = 48\,\mathrm{L/s}\) [eq.fluids.pump_affinity_flow].
- Head: \(H_2 = 18 \times 1.20^2 = 18 \times 1.44 = 25.9\,\mathrm{m}\) [eq.mechanical.affinity_head].
- Shaft power: \(P_2 = 15 \times 1.20^3 = 15 \times 1.728 = 25.9\,\mathrm{kW}\) [eq.mechanical.affinity_power].

Hydraulic power at the new point is \(\rho g Q H\). With \(\rho = 998\,\mathrm{kg/m^3}\), \(Q = 0.048\,\mathrm{m^3/s}\), and \(H = 25.9\,\mathrm{m}\), the product is \(998 \times 9.81 \times 0.048 \times 25.9 \approx 12.2\,\mathrm{kW}\).

Implied efficiency is \(12.2/25.9 \approx 0.47\). That matches the original point (\(998 \times 9.81 \times 0.040 \times 18 / 15000 \approx 0.47\)) because the law froze efficiency. If the vendor curve shows 62% at the mapped point, discard 25.9 kW and recompute shaft power from head, flow, density, and that efficiency. The 25.9 kW figure is the similarity estimate, not a motor-sizing stamp.

If the same impeller is instead trimmed from 200 mm to 180 mm at 1500 rpm, [eq.fluids.affinity_diameter] maps flow by \((180/200)^3 = 0.729\), so 40 L/s maps to about 29 L/s. Head and power for that trim are not given by the diameter equation on this page; take them from the trimmed-impeller curve.

## Head, pressure, and the motor nameplate

Catalogue head is metres of fluid. A discharge gauge reads pressure. For the 25.9 m cold-water point, differential pressure is \(\rho g H = 998 \times 9.81 \times 25.9 \approx 254\,\mathrm{kPa}\) (about 2.5 bar). The same 25.9 m on a brine at 1200 kg/m³ is about 305 kPa and a higher shaft power at the same efficiency. [eq.mechanical.affinity_head] moved the metres; density converts metres into pascals and into kilowatts.

Motor checks that belong with the cube law:

- Compare \(P_2\) with rated power and service factor. A 22 kW motor is short of the 25.9 kW corresponding point even if the process only “needs a bit more flow.”
- Confirm the VFD continuous-current rating at the new torque. Pump torque scales roughly with speed squared when affinity holds, because power scales with the cube and torque is power over speed.
- Check the coupling, the seal face speed, and the impeller peripheral speed. Tip speed is \(\pi D N\). A 20% speed increase is a 20% tip-speed increase and about a 44% increase in centrifugal stress, which is a mechanical limit outside these hydraulic equations.
- Record whether power is shaft power or wire power. Motor efficiency and VFD losses sit on top of [eq.mechanical.affinity_power].

## Intersecting a fixed system

Take a cold-water system that needs 8 m of static lift plus friction. At 40 L/s the friction and fitting head is 10 m, so the system needs 18 m and matches the 1500 rpm pump point above. Model turbulent friction as proportional to \(Q^2\): the friction coefficient is \(10 / (0.040)^2 = 6250\,\mathrm{s^2/m^5}\) when \(Q\) is in m³/s. System head is then \(H_s = 8 + 6250\,Q^2\).

At 1800 rpm the pump curve has been scaled, but the system equation has not. The old duty (48 L/s, 25.9 m) is only the image of the old point. On this system, 48 L/s would require \(8 + 6250 \times 0.048^2 = 22.4\,\mathrm{m}\), while the scaled pump offers 25.9 m at that flow. The pump has spare head, so the real intersection lies at a higher flow than 48 L/s, where the rising system curve meets the falling pump curve. Reading 48 L/s as “the answer” under-predicts flow and mis-states power.

The opposite error is also common. If static lift were 18 m and friction were negligible, the 1500 rpm pump just meets the duty at 40 L/s. At 1800 rpm the pump can develop 25.9 m at the image of that point, but the system still asks for about 18 m at every flow. The intersection runs out toward higher flow and lower head on the new curve. Affinity of the old point does not describe that runout.

A practical sequence:

1. Digitize or copy the tested head, power, and NPSHr curves at speed 1.
2. Multiply each flow by \(N_2/N_1\), each head by \((N_2/N_1)^2\), each power by \((N_2/N_1)^3\), and keep efficiency attached to the mapped point only if you accept the frozen-efficiency assumption.
3. Plot the system curve in the same head and flow units, using the fluid density you will actually pump.
4. Read the intersection. Then read power and NPSHr at that intersection, not at the image of the old duty.
5. If diameter changed at constant speed, scale flow with [eq.fluids.affinity_diameter] and take head from the trimmed curve rather than from the speed law.

## NPSH, recirculation, and temperature

Available NPSH is a property of the suction line, the liquid temperature, and the local atmospheric or vessel pressure. Affinity does not calculate it. What changes with speed is the flow at which you must evaluate suction losses, and the vendor’s required NPSH.

A widely used vendor approximation is that NPSHr at corresponding points scales something like speed squared, in the same family as head. Treat that as a screening rule from pump practice, not as one of the stored equations on this page. At the 1.2 speed ratio, an NPSHr of 3 m at the old point would be screened as \(3 \times 1.44 \approx 4.3\,\mathrm{m}\) at the image point. If the suction line only offers 4 m at the new, higher flow — losses in the suction pipe also rise — the margin disappears. Hot water makes this sharper: vapor pressure of water is about 2.3 kPa near 20 °C and about 101 kPa at 100 °C, so a condensate pump at 80–100 °C may have only a metre or two of available NPSH before any speed change.

Minimum continuous flow also moves. Operating a scaled pump near shutoff to “save energy” can raise radial thrust and temperature in the casing. The cube law says power is small at low speed; it does not say the impeller likes shutoff.

## Two liquids at one speed

Affinity across fluids is the case the assumptions warn about. Suppose the 1500 rpm water curve is proposed for a heat-transfer oil with viscosity near 50 mPa·s at the pumping temperature (a typical order for a warm thermal oil, not a cold start). Density might be 870 kg/m³. [eq.mechanical.affinity_power] assumed the same density, so even a perfect hydraulic head curve would draw less pressure rise (\(\rho g H\)) and a different shaft power. Viscous losses usually cut the head and the efficiency further. The right product is a water-to-oil correction chart or a factory test, with affinity reserved for speed changes on that oil curve afterward.

Slurries add solids settling and wear. Scaling yesterday’s water commissioning curve to today’s 15% slurry will miss both density and the derate.

## What to archive with the calculation

Record the reference curve (speed, diameter, fluid, temperature), the ratio applied, and whether the result is a corresponding point or a system intersection. Note density used for any power or pressure conversion. If a VFD supplies the new speed, record frequency and the motor's constant-torque or variable-torque setting; a pump is a variable-torque load only while the affinity assumptions hold.

Parallel and series layouts do not inherit a multiplied affinity factor. Scale each machine's curve, build the combined curve (add flows at equal head for parallel, add heads at equal flow for series), then intersect once. Two pumps at 80% speed are not one pump at 160% speed.

## Parallel machines and a numeric margin check

Two identical pumps in parallel share head and add flow only while both run at the speed used to build the combined curve. If one is slowed to 80% speed and the other stays at 100%, the slow machine's shutoff head scales by \(0.8^2 = 0.64\). When the common header pressure exceeds the slow pump's shutoff, that machine contributes no flow and may spin against a closed check valve. Affinity explains the shutoff drop; the header pressure comes from the system plus the fast pump.

Numeric sketch using the 1500 rpm curve whose shutoff is 24 m (assumption for this sketch: shutoff sits a third above the 18 m rated head, a typical shape for a radial single-stage machine, not a universal ratio). At 1200 rpm, shutoff maps to \(24 \times 0.64 = 15.4\,\mathrm{m}\). A partner pump holding 18 m at the header will dead-head the slowed machine. The cure is a combined-curve plot, not a hope that "80% speed means 80% of the station flow."

Power margin for the earlier 1800 rpm corresponding point: 25.9 kW shaft versus a 22 kW motor is a deficit of about 18%. A 30 kW motor covers 25.9 kW with about 14% spare before service factor. Spare on the motor nameplate is not spare NPSH. Write both numbers down.

## Field checklist before accepting a scaled duty

| Check | Pass condition for a screening calc | If it fails |
|---|---|---|
| Same machine family | Diameter, stages, and impeller pattern match the reference curve | Use the curve for the hardware actually installed |
| Corresponding point identified | You can point to the parent point on the reference curve | Do not scale a single nameplate duty as if it were the whole curve |
| Speed ratio moderate | Often within about 0.7–1.1 of tested speed for a first estimate | Ask the vendor; re-test if the ratio is large |
| Fluid | Same liquid, temperature, and gas-free condition as the test | Apply a viscous or slurry correction first |
| Efficiency | Frozen efficiency stated, or replaced by a mapped contour | Recompute power from \(\rho g Q H / \eta\) |
| System intersection | New pump curve crossed with the real system curve | The affinity image of the old duty is only a waypoint |
| Driver | Shaft power below motor rating with the project margin | Change motor, speed, or impeller |
| Suction | NPSHa above NPSHr at the new flow with project margin | Lower speed, lower temperature, or open the suction |
| Units | One flow unit, head in metres of the pumped fluid, power in kW | Convert before multiplying ratios |

Ratios are exact only inside the assumptions. A spreadsheet that shows 48.000 L/s has not measured the pump. Quote the result at the precision of the input curve, usually two or three significant figures for a catalogue duty.

## Failure modes

- Applying the cube law to a positive-displacement pump. Those machines move a volume per revolution set by displacement; head is mostly the system, and power is closer to pressure times flow than to an \(N^3\) fan law.
- Using affinity across a change of number of stages or a change from radial to axial hydraulics.
- Ignoring the driver. A 15 kW motor on the 1500 rpm point cannot deliver the 25.9 kW corresponding point at 1800 rpm.
- Treating a throttled duty as a pump-curve point. Close the valve in the system curve, then read the intersection.
- Mixing gauge heads. Catalogue head is usually metres of fluid pumped. Plant gauges read pressure. Convert with the actual density before comparing.

Cavitation, recirculation, and driver overload are the usual field consequences of a bad scale-up. The algebra can be perfect and the machine still fail the mechanical or NPSH check.

## Fans, compressors, and the density term

The same kinematic ratios are often quoted for fans. A fan's pressure rise is small compared with atmospheric pressure, so inlet density stays nearly constant and the power cube looks like the pump law. A blower or compressor that changes density along the machine does not obey an incompressible \(N^3\) power rule from inlet conditions alone. This page's equations are pump affinity statements for similar incompressible operation. If the machine is moving air at a pressure ratio near 1.0–1.1, the incompressible screen is often still used, with density evaluated at inlet. Above that, use a fan or compressor map.

Keep speed in a consistent unit inside the ratio. 1800 rpm / 1500 rpm equals 30 s⁻¹ / 25 s⁻¹. Mixing rpm with hertz of a VFD without the motor pole count will invent a false ratio: 60 Hz on a 4-pole motor is about 1800 rpm synchronous before slip, not 60 rpm.

## Limits and links

Affinity is a similarity transform of an existing characteristic. It assumes geometric likeness, a comparable hydraulic regime, and efficiency that you either neglect on purpose or put back in from a curve. Large speed ratios, trims, viscous liquids, and gas entrainment all push the estimate into vendor data or a new test.

Intersect the scaled curve with the piping in [Pump curves & operating point](topic.html?id=pump-curves). Resistance that sets the system curve is covered in [Darcy–Weisbach equation](topic.html?id=darcy-weisbach) and [Minor losses](topic.html?id=minor-losses). The dimensionless basis for similarity ratios sits in [Dimensional analysis](topic.html?id=dimensional-analysis).
