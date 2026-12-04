---
id: continuity-equation
title: Continuity equation
domain: Mechanical
status: outline
blurb: Apply conservation of mass to ducts, junctions, and control volumes.
tags:
- fluids
- conservation
methodologies:
- conservation-laws
requires:
- continuum-and-properties
- derivatives
equations:
- eq.fluids.continuity
- eq.fluids.mass_flow
- eq.math.divergence
- eq.fluids.continuity_incomp
- eq.fluids.euler_eq_along
citations:
- cite.mechchem-doe-continuity
---

# Continuity equation

Continuity answers a mass question: for the control volume you drew, what is the relation among the streams that enter, the streams that leave, and the mass stored inside. At steady state the stored mass is constant, so the mass-flow rates balance. Volume flow balances only when density is the same on every stream you are comparing. That distinction is the whole practical content of the duct form.

The steady port statement is

$$
\sum_{in}\rho A V = \sum_{out}\rho A V
$$

[eq.fluids.continuity] assumes steady state, so no mass accumulates in the control volume, and each port is represented by a cross-section-average normal velocity. Density sits inside the sum. Dropping \(\rho\) is a second assumption, not a simplification you get for free.

One port’s contribution is the mass-flow definition

$$
\dot{m}=\rho A V
$$

[eq.fluids.mass_flow] is the one-dimensional mean-velocity form. \(A\) is the area normal to the bulk velocity \(V\), and \(\rho\) is the density that belongs with that average. A laminar profile and a turbulent profile can share the same \(V\) and the same \(\dot{m}\) while the centerline speed differs. Continuity constrains the average, not the peak.

## Incompressible ducts

When density is uniform and steady, a single inlet and a single outlet reduce to equal volume flows:

$$
A_1 V_1=A_2 V_2
$$

[eq.fluids.continuity_incomp] assumes steady incompressible flow and section averages. Halving the area doubles the mean speed. The result is exact for the averages; it says nothing about pressure. Pressure comes from momentum or from a mechanical-energy balance.

**Checkable example.** Cold water, density treated as constant, flows steadily through a contraction from \(A_1 = 0.10\,\mathrm{m^2}\) to \(A_2 = 0.05\,\mathrm{m^2}\). The mean inlet speed is \(2.0\,\mathrm{m/s}\).

Outlet speed: \(V_2 = V_1 A_1/A_2 = 4.0\,\mathrm{m/s}\).

Mass flow at either section, using \(\rho = 998\,\mathrm{kg/m^3}\): \(\dot{m} = 998 \times 0.10 \times 2.0 = 200\,\mathrm{kg/s}\) (199.6 kg/s if you keep 998 rather than 1000). The outlet calculation \(998 \times 0.05 \times 4.0\) returns the same 200 kg/s. A density of 1000 kg/m³ instead of 998 changes the mass flow by 0.2% and does not change \(V_2\) while the incompressible assumption holds.

The same areas carrying air at \(\rho_1 = 1.20\,\mathrm{kg/m^3}\) and \(V_1 = 20\,\mathrm{m/s}\) pass \(\dot{m} = 1.20 \times 0.10 \times 20 = 2.40\,\mathrm{kg/s}\). If the air is heated or expanded so that \(\rho_2 = 0.80\,\mathrm{kg/m^3}\) at \(A_2 = 0.02\,\mathrm{m^2}\), then \(V_2 = \dot{m}/(\rho_2 A_2) = 2.40/(0.80 \times 0.02) = 150\,\mathrm{m/s}\). Area ratio alone would have predicted \(V_2 = 20 \times 0.10/0.02 = 100\,\mathrm{m/s}\). The missing 50 m/s is the density change. Gas-duct calculations that copy the liquid area rule will miss both speed and the dynamic pressure that follows from it.

## Junctions and branches

A tee is the same sum with more than two ports. Label every branch. Steady water at 998 kg/m³:

| Port | Role | Area | Mean speed | Volume flow | Mass flow |
|---|---|---|---|---|---|
| 1 | Inlet | 0.020 m² | 1.5 m/s | 0.030 m³/s | 29.9 kg/s |
| 2 | Outlet | 0.010 m² | 2.0 m/s | 0.020 m³/s | 20.0 kg/s |
| 3 | Outlet | 0.010 m² | to find | to find | to find |

Mass balance requires port 3 to carry \(29.9 - 20.0 = 9.9\,\mathrm{kg/s}\). With constant density that is \(0.010\,\mathrm{m^3/s}\), so \(V_3 = 1.0\,\mathrm{m/s}\). If a measurement says port 3 is dry or flowing the other way, the control volume is wrong or the flow is unsteady: a filling branch is accumulation, which [eq.fluids.continuity] has set to zero.

Sign convention: pick “in” and “out” from the boundary you drew, not from a P&ID arrow that may be the normal operating direction. Reverse flow is an inlet on the day it reverses. Leaks are extra outlets. A relief valve that lifts is a port, not a residual in the error bar.

Species continuity is a different balance. Total mass can close while a reactant is consumed. [Mass balances](topic.html?id=mass-balances) adds generation terms for species. The equations on this page are total mass.

## Filling, draining, and other transients

Steady continuity is the wrong equation while a tank level, a gas-receiver pressure, or a line pack is changing. The general statement is accumulation equals mass in minus mass out. For a liquid tank with a free surface and constant density, that becomes area of the surface times \(dh/dt\) equal to \(Q_\mathrm{in} - Q_\mathrm{out}\).

Worked tank. A 4.0 m² vertical vessel receives 15 L/s and discharges 9 L/s, both liquid, density constant. Net inflow is 6 L/s = 0.006 m³/s. Level rise rate is \(0.006/4.0 = 0.0015\,\mathrm{m/s}\), or 5.4 m/h. The port form [eq.fluids.continuity] would have required 15 L/s out as well. Using it during a fill will invent a phantom outlet.

A gas receiver is the same idea with density inside the accumulation. Mass in the vessel is \(\rho V_\mathrm{vessel}\) only while one density describes the contents. Charging from a compressor raises \(\rho\). You cannot close the balance with volume flow at the inlet flange unless you also integrate \(d(\rho V)/dt\).

Water hammer and slow valve moves sit between these limits. Over a few pipe transits the mass stored by liquid compressibility is small, and an incompressible model plus a wave speed is the usual screen. Over a long gas pipeline, line pack is the accumulation term and it is first-order.

## From the integral statement to a derivative

The divergence theorem converts a surface flux into a volume integral:

$$
\iiint_{V}(\nabla\cdot\mathbf{F})\,dV=\iint_{S}\mathbf{F}\cdot\mathbf{n}\,dS
$$

[eq.math.divergence] assumes a sufficiently smooth field and an outward normal. It is not itself a mass balance. Applied to the mass flux \(\mathbf{F} = \rho\mathbf{v}\), the surface integral is net outflow, and the theorem says that net outflow equals the integral of \(\nabla\cdot(\rho\mathbf{v})\). Local conservation then reads \(\partial\rho/\partial t + \nabla\cdot(\rho\mathbf{v}) = 0\) when there is no mass source. The port sum [eq.fluids.continuity] is what remains after you integrate that statement over a steady duct and collapse each cross-section to \(\rho A V\). If a calculation only needs flange-to-flange mass flow, stop at the port sum. The differential form is what a CFD mesh enforces cell by cell; see [CFD intro](topic.html?id=cfd-intro).

## Euler’s equation is momentum, not mass

Streamwise inviscid momentum is a neighbor attached to this topic because it sits next to continuity in the duct equations, not because it follows from mass conservation:

$$
\frac{\partial V}{\partial t}+V\frac{\partial V}{\partial s}=-\frac{1}{\rho}\frac{\partial p}{\partial s}+g_s
$$

[eq.fluids.euler_eq_along] assumes an inviscid continuum. \(s\) is the streamwise coordinate and \(g_s\) is the body-force component along \(s\). Continuity can give you \(V(s)\) once density and area are known. Euler (or a friction-inclusive momentum balance) is what turns that speed into a pressure gradient. Bernoulli is a further integral of Euler after extra assumptions: steady flow, and a density that allows the pressure term to be integrated. Those extra assumptions are not in [eq.fluids.euler_eq_along]. A pipe with wall friction needs a shear term this equation does not carry; use [Darcy–Weisbach equation](topic.html?id=darcy-weisbach) for the fully developed frictional drop.

## Mean velocity and the profile you did not measure

\(V\) in [eq.fluids.mass_flow] is the area average of the normal velocity, \(V = (1/A)\int v_n\,dA\), with density inside the average when \(\rho\) varies across the section. A centerline traverse on a turbulent pipe reads a speed higher than \(V\); the centerline is often on the order of 1.1–1.2 times the bulk velocity in fully developed turbulent pipe flow (a typical profile fact, not a code factor). Using the centerline reading as \(V\) overstates mass flow by that ratio.

Open-channel and partly filled pipes need the flowing area, not the pipe’s full bore. A 100 mm pipe that is half full does not have \(A = \pi D^2/4\). Closed-conduit formulas also assume the wall is the boundary of \(A\).

Two-phase flow can be given a mixture density and a mixture velocity, but only after you define them. A superficial velocity (phase volume flow divided by total area) is not the velocity inside the liquid slugs. Continuity of each phase, plus a void fraction, is the honest split. [Two-phase boiling channel](topic.html?id=two-phase-boiling-channel) is where that split starts to matter.

## Typical scales

| Stream | Density used | Area | Bulk speed | Mass flow | Comment |
|---|---|---|---|---|---|
| Cold water, 50 mm bore | 998 kg/m³ | 1.96×10⁻³ m² | 1.5 m/s | 2.9 kg/s | A common liquid-line speed; guideline, not a limit |
| Cold water, same pipe | 998 kg/m³ | 1.96×10⁻³ m² | 3.0 m/s | 5.9 kg/s | Upper end of many utility guidelines |
| Air, 200 mm duct, 20 °C | 1.20 kg/m³ | 0.0314 m² | 8 m/s | 0.30 kg/s | Typical low-pressure ventilation speed |
| Steam vapor, low pressure | from tables | must match the bore | from \(\dot{m}/(\rho A)\) | process value | Density from [Steam tables](topic.html?id=steam-tables), not from the liquid |

Liquid velocities of about 1–3 m/s in steel utility lines are a widely used economic and erosion guideline. Compressor suction lines are often sized slower than discharge lines because the gas is less dense and the pressure drop hurts inlet volumetric efficiency. Continuity will accept any speed; the piping class and the erosion or noise limit will not.

## Unit traps that silently break the sum

- Mixing L/s with m³/h. 15 L/s is 54 m³/h, not 15 m³/h.
- Using nominal pipe size as \(D\). A DN 100 Schedule 40 steel bore is about 102 mm; a Schedule 80 bore is smaller. Area goes with the square of the bore you measured.
- Taking \(A\) as the heat-transfer area or the valve’s catalog \(C_v\) area. Flow area is the cross-section the mean velocity crosses.
- Applying a volume-flow balance to a compressor inlet and outlet. Mass balances; inlet volume flow is larger when the gas is compressed.
- Forgetting a density correction when a liquid is hot. Water at 80 °C is near 972 kg/m³. A volumetric meter still needs \(\rho\) before the result is a mass flow.

Standard volumetric flow (for example a gas stated at 0 °C and 101.325 kPa) is a reporting convention. Convert it to actual density at the flange before multiplying by the actual area and the actual velocity. [Ideal gas model](topic.html?id=ideal-gas) is the usual conversion when the gas is dilute.

## Failure modes

- Closing a steady balance on a vessel whose level or pressure is moving.
- Dropping a branch because it is “normally closed.” Credit only valves that are shut on the case you are calculating, and check leak-by if the case is a safety isolation.
- Using continuity to predict a pressure drop. Equal mass flow is compatible with almost any \(\Delta p\); friction, fittings, and machines set \(\Delta p\).
- Averaging two densities and then using [eq.fluids.continuity_incomp]. If density changes, stay with [eq.fluids.continuity].
- Ignoring accumulation of liquid in a “gas” line (condensate) or of gas in a liquid line (a high point). The phase you did not draw is still mass, and it leaves or floods on its own schedule.
- Applying a single \(V\) through a porous plate, a tube bank, or a half-closed butterfly valve. The open area, not the pipe area, defines the local speed. The pipe-area \(V\) remains the right average for the upstream port.

Negative density, negative area, and a mass balance that only closes after a 30% “leak term” with no leak path are calculation failures, not fluid phenomena. Find the missing stream or the unit error.

## Standard gas volume is not the flange volume

A compressor data sheet that says 100 Nm³/h means a volume flow referred to a standard state, often 0 °C and 101.325 kPa, not the volume crossing the suction flange. For dry air, \(R_\mathrm{specific} \approx 287\,\mathrm{J/(kg\cdot K)}\), the standard density is \(101325/(287 \times 273.15) = 1.293\,\mathrm{kg/m^3}\). Mass flow is \(100 \times 1.293 = 129\,\mathrm{kg/h} = 0.0359\,\mathrm{kg/s}\).

At a suction state of 20 °C and 500 kPa absolute, \(\rho = 500000/(287 \times 293.15) = 5.94\,\mathrm{kg/m^3}\). The actual volume flow is \(0.0359/5.94 = 0.00604\,\mathrm{m^3/s}\), about 22 m³/h. Continuity at the flange uses 22 m³/h and 5.94 kg/m³. Using 100 m³/h with the suction density overstates mass flow by a factor of about 4.6. The factor is the pressure ratio times the temperature correction, which is exactly what the ideal-gas density ratio encodes. See [Ideal gas model](topic.html?id=ideal-gas).

## Bore, not nominal size

Area scales with the square of the internal diameter. For steel pipe the nominal size is not the bore.

| Designation | Typical bore | Area | Speed for 5.0 kg/s of water at 998 kg/m³ |
|---|---|---|---|
| NPS 2 Schedule 40 | 52.5 mm | 2.16×10⁻³ m² | 2.3 m/s |
| NPS 4 Schedule 40 | 102.3 mm | 8.21×10⁻³ m² | 0.61 m/s |
| NPS 4 Schedule 80 | 97.2 mm | 7.42×10⁻³ m² | 0.68 m/s |

Bores are standard ASME B36.10 values rounded to 0.1 mm. The Schedule 80 pipe is the same nominal size as Schedule 40 and carries the same mass flow at a 10% higher speed because its area is about 10% smaller. A velocity limit written against “4 inch pipe” without the schedule is unfinished. Plastic and lined pipe have their own internal diameters; look them up on the product sheet before computing \(V = \dot{m}/(\rho A)\).

## A short reporting checklist

- Sketch the control volume and name every port, including vents, drains, and seal leaks you intend to neglect. State the neglect.
- Record steady or unsteady. If unsteady, state the accumulation (level rate or \(d\rho/dt\)).
- Give \(\rho\) with temperature and, for a gas, absolute pressure.
- Give \(A\) with the bore you used.
- Say whether \(V\) is a bulk mean. If it came from a centerline traverse, apply a profile factor or stop calling it \(V\) in [eq.fluids.mass_flow].
- Check the sum in one unit system. Convert L/min and m³/h before adding.
- For a branch, confirm the implied velocity is in a plausible band (liquids often 1–3 m/s in utility steel; gases often several to a few tens of metres per second in low-pressure ducts). A 40 m/s water result is usually a unit error, not a design.

These bands are guidelines for spotting mistakes. Erosion, noise, and pressure drop can force a different speed, and continuity will still hold at that different speed.

## What to write next to the number

State whether the result is a bulk velocity, a volume flow, or a mass flow. State the density and its temperature. State that the balance is steady, or show the accumulation term if it is not. For a junction, list every port. A single downstream speed copied into a pump data sheet is incomplete until the system curve confirms that this speed’s flow is the flow the pump will actually run; see [Pump curves & operating point](topic.html?id=pump-curves).

## Pumps and density changes along a header

A pump does not create mass. The steady mass flow into the suction flange equals the steady mass flow out of the discharge flange, including seal leak-off if that stream leaves the control volume. Volumetric efficiency is about internal recirculation and compressibility, not about a violation of [eq.fluids.continuity]. When a data sheet shows suction and discharge volume flows that differ for a liquid pump, the usual causes are a unit mismatch, a seal flow omitted on one side, or a density change across a hot service that was ignored.

Along a header that heats a liquid, density drops and bulk velocity rises even though \(\dot{m}\) and the bore stay fixed. Water heated from 20 °C (\(\rho \approx 998\,\mathrm{kg/m^3}\)) to 80 °C (\(\rho \approx 972\,\mathrm{kg/m^3}\)) speeds up by \(998/972 \approx 2.7\%\) in the same pipe. That is a small continuity correction next to viscosity’s effect on friction, but it is the correction that keeps the mass balance honest. Gas heaters and coolers produce order-one speed changes; those belong in [Introduction to compressible flow](topic.html?id=compressible-flow-intro) once Mach number is no longer small.

## A one-page audit of a balance that “almost” closes

When the summed outlets miss the inlet by more than the flow-meter tolerance, walk this list before you add a fictitious leak.

- Convert every stream to kg/s in one column. Percent error in mixed units is meaningless.
- Confirm which streams are actual and which are standard volume.
- Check that a “closed” bypass is closed in the case, not just normally closed.
- Look for a density that was evaluated at 15 °C on a 90 °C line.
- Look for accumulation: a level that changed during the test is a legitimate third term.
- Check the bore used for any velocity-inferred flow. One schedule size off is a 5–15% area error on small steel pipe.
- If two meters disagree and the pipe is full of liquid, believe the mass balance and calibrate the meters. Liquid density is the easy property; the meters are the usual fault.

A balance that closes to 1% on a liquid with calibrated meters is a good plant test. A balance that closes only after \(\rho\) was adjusted by 10% has used density as a fudge factor. Water’s density between 10 °C and 30 °C changes by well under 1%.

## Limits and links

[eq.fluids.continuity] is steady total mass, written with section-average port velocities. [eq.fluids.mass_flow] is one port. [eq.fluids.continuity_incomp] is the constant-density, two-port reduction. [eq.math.divergence] is the calculus identity behind the differential form, not a flange balance. [eq.fluids.euler_eq_along] is inviscid streamwise momentum; it uses the velocity field continuity helped determine and does not replace the mass sum.

Density and the continuum premise are in [Continuum hypothesis & fluid properties](topic.html?id=continuum-and-properties). Mechanical energy along a streamline, once mass flow has fixed the speeds, is [Bernoulli equation](topic.html?id=bernoulli). Compressible ducts where density and Mach number move together are in [Introduction to compressible flow](topic.html?id=compressible-flow-intro).
