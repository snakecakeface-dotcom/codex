---
id: friction-factor
title: Pipe friction factor
domain: Mechanical
status: outline
blurb: Select Darcy friction factor from Reynolds number and relative roughness.
tags:
- fluids
- friction
methodologies:
- dimensionless-correlations
requires:
- darcy-weisbach
- numerical-methods
equations:
- eq.fluids.laminar_friction
- eq.fluids.reynolds_number_pipe
- eq.fluids.darcy_weisbach_pressure
- eq.fluids.colebrook_idea
citations:
- cite.mechchem-doe-head-loss
- cite.mechchem-doe-flow-regimes
---

# Pipe friction factor

The Darcy friction factor is the dimensionless number that turns a pipe’s Reynolds number and relative roughness into the frictional pressure drop of a straight run. This page answers how to choose it. The pressure drop itself is the Darcy–Weisbach relation; the factor \(f\) is the part that depends on the regime.

In the pressure-drop formula

$$
\Delta p = f\,\frac{L}{D}\,\frac{\rho V^{2}}{2}
$$

[eq.fluids.darcy_weisbach_pressure] uses a Darcy \(f\). The Fanning friction factor, common in some heat-transfer texts, is one quarter of this Darcy value. Substituting a Fanning number into the equation above understates \(\Delta p\) by a factor of four. If a source does not name the definition, check whether laminar flow is written as \(16/\mathrm{Re}\) (Fanning) or \(64/\mathrm{Re}\) (Darcy).

## Laminar circular pipes

For steady, fully developed laminar flow of a Newtonian fluid in a circular pipe,

$$
f_D=\frac{64}{\mathrm{Re}_D}
$$

[eq.fluids.laminar_friction] assumes constant properties. Roughness does not appear. The Reynolds number is

$$
\mathrm{Re}_{D} = \frac{\rho V D}{\mu} = \frac{V D}{\nu}
$$

[eq.fluids.reynolds_number_pipe] assumes a continuum Newtonian fluid, with \(D\) the hydraulic diameter when the definition is extended beyond a round pipe. The laminar friction law above is specifically circular. A laminar annulus or a rectangular duct has a different constant than 64, even at the same \(\mathrm{Re}_{D_h}\).

**Checkable example.** Smooth circular pipe, \(\mathrm{Re}_D = 1000\).

\(f_D = 64/1000 = 0.064\).

At \(\mathrm{Re}_D = 500\), \(f_D = 0.128\). At \(\mathrm{Re}_D = 2000\), \(f_D = 0.032\). These are exact consequences of the laminar law, not chart readings. They remain valid only while the flow stays laminar and fully developed.

Oil illustration. \(\rho = 900\,\mathrm{kg/m^3}\), \(\mu = 0.08\,\mathrm{Pa\cdot s}\), \(V = 0.80\,\mathrm{m/s}\), \(D = 40\,\mathrm{mm}\).

\(\mathrm{Re}_D = 900 \times 0.80 \times 0.040 / 0.08 = 360\).

\(f_D = 64/360 = 0.178\).

That factor, not 0.02, is what belongs in [eq.fluids.darcy_weisbach_pressure]. The 0.02 habit is a turbulent-water memory.

## Where laminar ends

For a commercial circular pipe the usual engineering bands are:

| \(\mathrm{Re}_D\) | What to use for a circular pipe | Basis |
|---|---|---|
| Below about 2300 | \(f_D = 64/\mathrm{Re}_D\) | Classical laminar pipe result; transition is not a sharp universal line |
| About 2300–4000 | Treat \(f\) as uncertain; evaluate both neighbors | Transitional; inlet disturbances and roughness can trip the flow either way |
| Above about 4000 | Colebrook–White or a Moody reading | Turbulent correlation range for commercial pipe |

These bands are guidelines for internal pipe flow, inherited from Reynolds’ dye experiments and later practice. A smooth entrance can stay laminar past 2300. A rough entrance, a valve, or a pump discharge can be turbulent at a lower nominal Re. If the duty sits in the middle band, size the pump for the higher plausible \(f\) or change the diameter so the operating Re leaves the band.

At \(\mathrm{Re}_D = 40{,}000\) an ordinary pipe is turbulent. The laminar formula would give \(64/40000 = 0.0016\), which is far below any Moody-chart value and must not be used. Roughness at that Re can move \(f\) by tens of percent.

## Turbulent \(f\): Colebrook–White

$$
\frac{1}{\sqrt{f}}=-2\log_{10}\!\left(\frac{\varepsilon/D}{3.7}+\frac{2.51}{\mathrm{Re}\sqrt{f}}\right)
$$

[eq.fluids.colebrook_idea] assumes fully developed turbulent pipe flow. The logarithm is base 10. \(\varepsilon/D\) is relative roughness. Because \(f\) appears on both sides, solve by iteration:

1. Guess \(f = 0.02\).
2. Evaluate the right-hand side.
3. Invert: \(f = 1/(\mathrm{RHS})^2\).
4. Repeat until \(f\) stops changing in the fourth significant figure.

Worked turbulent point. \(\mathrm{Re}_D = 1.0 \times 10^{5}\), \(\varepsilon/D = 0.001\).

The iteration converges to \(f \approx 0.0222\).

A smooth-pipe evaluation at the same Re (\(\varepsilon/D = 0\)) converges to \(f \approx 0.0180\). The roughness in this example raises \(f\) by about 20%. That is a pump-head difference, not a rounding difference.

A second point, closer to a plant line: commercial steel \(\varepsilon = 0.045\,\mathrm{mm}\), \(D = 50\,\mathrm{mm}\), so \(\varepsilon/D = 9.0 \times 10^{-4}\), \(\mathrm{Re}_D = 1.0 \times 10^{5}\). The same iteration gives \(f \approx 0.022\). Using the smooth value 0.018 here would understate friction by about 20%.

Explicit approximations (Swamee–Jain and others) exist to avoid the iteration. They are not stored on this topic. If you use one, check it against Colebrook at the Re and \(\varepsilon/D\) you care about, especially for \(\varepsilon/D > 0.01\) or Re near the bottom of the turbulent range. [Numerical methods](topic.html?id=numerical-methods) is the right home for the iteration itself; a dozen fixed-point steps are enough for hand calculation, and a spreadsheet solves it without drama.

## Moody chart, same information

The Moody chart is Colebrook plotted as \(f\) versus Re for a family of \(\varepsilon/D\) curves, with the laminar branch \(64/\mathrm{Re}\) drawn at the left. Reading procedure:

- Compute \(\mathrm{Re}_D\) with properties at bulk temperature.
- Compute \(\varepsilon/D\) with \(D\) the internal diameter and \(\varepsilon\) the equivalent sand-grain roughness.
- If laminar, read or calculate \(64/\mathrm{Re}\). The curves of \(\varepsilon/D\) do not apply.
- If turbulent, follow the \(\varepsilon/D\) curve. Interpolate between labeled curves in the logarithm of \(\varepsilon/D\), not linearly in a way that jumps over a decade.
- Fully rough curves flatten: \(f\) stops falling as Re rises. Further “precision” on Re does not change \(f\).

Commonly tabulated \(\varepsilon\) values (Moody / Crane order of magnitude, not a measurement of your pipe): drawn tubing 0.0015 mm, commercial steel 0.045 mm, galvanized steel 0.15 mm, cast iron about 0.25 mm, concrete from a few tenths of a millimetre to several millimetres depending on finish. Tuberculated water pipe can be millimetres. When \(\varepsilon\) is that uncertain, bracket \(f\) rather than reporting a single three-digit value.

## What \(f\) does inside the pressure drop

Take the laminar check, \(f = 0.064\), and a short line \(L/D = 500\), \(\rho = 900\,\mathrm{kg/m^3}\), \(V = 0.5\,\mathrm{m/s}\).

\(\Delta p = 0.064 \times 500 \times 900 \times 0.25 / 2 = 3.6\,\mathrm{kPa}\).

The same geometry with a mistaken turbulent \(f = 0.02\) would give 1.1 kPa. The factor is the whole story; \(L\), \(D\), \(\rho\), and \(V\) were unchanged.

Turbulent scaling is different. Because \(f\) depends weakly on Re, doubling \(V\) almost quadruples \(\Delta p\), not exactly, because the new Re lowers \(f\) slightly on a smooth wall and hardly at all on a fully rough wall. Laminar scaling is stronger in viscosity and weaker in velocity: \(f \propto 1/V\), so \(\Delta p \propto f V^2 \propto V\). A laminar oil line’s pressure drop is nearly proportional to flow rate and to viscosity. A turbulent water line’s pressure drop is nearly proportional to flow squared. Using the wrong proportionality when you extrapolate a single test point is the error this distinction prevents.

## Non-circular ducts and the 64

Hydraulic diameter \(D_h = 4A/P\) is the right length in [eq.fluids.reynolds_number_pipe] for many ducts, and it is the \(D\) people insert into Darcy–Weisbach. The laminar coefficient is not universally 64.

| Shape, laminar, fully developed | Darcy \(f \times \mathrm{Re}_{D_h}\) | Use |
|---|---|---|
| Circular | 64 | [eq.fluids.laminar_friction] |
| Square duct | about 57 | Geometry-specific laminar result |
| 2:1 rectangle | about 62 | Geometry-specific |
| Parallel plates (wide) | 96 | Geometry-specific |
| Annulus | depends on radius ratio | Do not assume 64 |

The non-circular laminar numbers are standard fully developed results, quoted here as order-of-magnitude reminders that “64” is the circle. Turbulent Colebrook with \(D_h\) is a workable engineering extension for compact shapes not too far from round; it is weaker for very flat ducts and for ducts with corners that trap secondary flow. Corrugated hose, helical coils, and finned passages need their own correlations. Coils add centrifugal secondary flow and a higher \(f\) than the straight-pipe value at the same Re.

## Transition is a sensitivity problem

Suppose a cooling loop can land at \(\mathrm{Re}_D = 3000\) depending on oil temperature. Laminar arithmetic says \(f = 64/3000 = 0.021\). A turbulent estimate at \(\varepsilon/D = 0.001\) is roughly 0.04 (Colebrook’s turbulent formula is already outside its assumption here; the point is that the two pictures disagree). Head loss could differ by about a factor of two depending on whether the entrance trips the flow. Report a band, or resize so Re is either clearly laminar or clearly turbulent at the temperatures you will actually run. A single \(f\) quoted to three decimals in this band is false precision.

## Entrance length

Fully developed laminar flow needs an entrance on the order of \(0.06\,\mathrm{Re}_D\) diameters (a common engineering estimate). At \(\mathrm{Re}_D = 1000\) that is about 60 diameters. A 40 mm line needs about 2.4 m before the \(64/\mathrm{Re}\) factor is the local friction factor. Turbulent entrance lengths are shorter, often 10–40 diameters. Instrument tubing and heat-exchanger headers are frequently not fully developed. Using the fully developed \(f\) there is a screen, not a prediction of the first few centimetres. Add an entrance loss from [Minor losses](topic.html?id=minor-losses) when the entrance itself is a sharp or rounded inlet.

## Temperature and the property you forgot

Water near 20 °C has \(\mu \approx 1.0 \times 10^{-3}\,\mathrm{Pa\cdot s}\). Near 5 °C it is about \(1.5 \times 10^{-3}\). Near 50 °C it is about \(0.55 \times 10^{-3}\). In laminar flow, \(f\) scales directly with \(\mu\). In turbulent flow the effect is weaker but still moves the operating point of a long line. Oils are worse: a hydraulic oil can change viscosity by an order of magnitude between a cold start and a 50 °C running temperature. Compute \(f\) at both states. The cold state often sets the motor power and the relief valve; the hot state sets the flow when the system curve flattens.

Gas viscosity rises with temperature, opposite to liquids. A hot air line is more viscous, not less. Density also falls. Both enter \(\mathrm{Re}_D\).

## Failure modes

- Multiplying a Fanning \(f\) by \(L/D\) inside a Darcy formula.
- Using Colebrook for \(\mathrm{Re}_D < 2300\).
- Using \(64/\mathrm{Re}\) for a square duct and calling it exact.
- Reading \(\varepsilon\) in millimetres and \(D\) in metres, so \(\varepsilon/D\) is 1000 times too small and the pipe looks smooth.
- Taking \(\varepsilon\) from a new-steel table for a 30-year cooling-water main.
- Ignoring transition and publishing one system curve.
- Applying a straight-pipe \(f\) to a globe valve. The valve is a \(K\) or a \(C_v\), not a length of pipe, unless you deliberately convert and do it once. See [Minor losses](topic.html?id=minor-losses).
- Letting a solver return \(f = 0\) or a negative logarithm argument because Re was left at zero during a warmup iteration. Guard the Reynolds number.

The friction factor does not contain elevation, pumps, or fittings. A system head that includes only \(h_f\) will not close against a gauge pair that also sees a riser.

## Limits and links

[eq.fluids.laminar_friction] is the circular, fully developed, laminar Darcy factor. [eq.fluids.colebrook_idea] is the turbulent implicit factor. [eq.fluids.reynolds_number_pipe] is the input that chooses between them. [eq.fluids.darcy_weisbach_pressure] is where \(f\) goes next.

The loss formula and hydraulic diameter are developed in [Darcy–Weisbach equation](topic.html?id=darcy-weisbach). Regime language is in [Reynolds number](topic.html?id=reynolds-number). The system curve that consumes \(f\) is used in [Pump curves & operating point](topic.html?id=pump-curves). Iteration practice sits with [Numerical methods](topic.html?id=numerical-methods).
