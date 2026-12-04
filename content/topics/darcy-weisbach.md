---
id: darcy-weisbach
title: Darcy–Weisbach equation
domain: Mechanical
status: outline
path: articles/darcy-weisbach.html
blurb: Major frictional pressure / head loss in pipes.
tags:
- fluids
- friction
methodologies:
- dimensionless-correlations
- transport-phenomena
requires:
- reynolds-number
- bernoulli
equations:
- eq.fluids.darcy_weisbach_pressure
- eq.fluids.friction_factor_darcy
- eq.fluids.reynolds_number_pipe
- eq.fluids.hydraulic_diameter
- eq.fluids.colebrook_idea
harness_tools:
- calculate_pressure_loss
sources:
- title: Wikipedia — Darcy–Weisbach equation
  url: https://en.wikipedia.org/wiki/Darcy%E2%80%93Weisbach_equation
  note: Formula + history
- title: Wikipedia — Moody chart
  url: https://en.wikipedia.org/wiki/Moody_chart
  note: Friction factor chart
- title: Colebrook–White (via Wikipedia)
  url: https://en.wikipedia.org/wiki/Darcy_friction_factor_formulae
  note: Friction formulae survey
---

# Darcy–Weisbach equation

The Darcy–Weisbach equation answers how much pressure, or how much head, a straight run of pipe consumes in wall friction. It is the major-loss term in a system curve. It does not include elbows, valves, entrances, or a pump. Those are added beside it, not inside \(L\), unless you have already converted them to an equivalent length on purpose.

The pressure form is

$$
\Delta p = f\,\frac{L}{D}\,\frac{\rho V^{2}}{2}
$$

[eq.fluids.darcy_weisbach_pressure] assumes incompressible flow, or a density evaluated at a chosen reference state, fully developed major loss in a circular pipe, and a Darcy friction factor \(f\) taken from a laminar or turbulent correlation that matches the regime. \(L\) is pipe length, \(D\) is inner diameter, \(\rho\) is density, and \(V\) is bulk mean velocity.

The same physics in metres of fluid is

$$
h_f=f\frac{L}{D}\frac{V^{2}}{2g}
$$

[eq.fluids.friction_factor_darcy] assumes incompressible duct flow. Divide \(\Delta p\) by \(\rho g\) and you recover \(h_f\). Head in metres is convenient when a pump curve is plotted in metres. Pressure in pascals is convenient when a vessel design pressure is in bar. Mixing “metres of water” with a brine pipe without converting density will offload the error into the pump selection.

This \(f\) is the Darcy friction factor. The Fanning friction factor is one quarter of the Darcy value, because Fanning uses wall shear over \(\rho V^2/2\) while Darcy folds a factor of 4 into \(f\) so that the \(L/D\) formula looks like the one above. A chart or a paper that does not say which \(f\) it plotted is not usable until you know. Both stored equations are Darcy forms.

## What has to be known before \(f\) is known

The pipe Reynolds number picks the regime:

$$
\mathrm{Re}_{D} = \frac{\rho V D}{\mu} = \frac{V D}{\nu}
$$

[eq.fluids.reynolds_number_pipe] assumes a continuum Newtonian fluid. For a non-circular duct, \(D\) in this definition is the hydraulic diameter when you are extending the pipe correlation. Kinematic viscosity \(\nu = \mu/\rho\). Properties belong at the bulk temperature of the run you are sizing. Water’s viscosity falls by a factor of about three between 10 °C and 50 °C, and \(f\) in laminar flow moves by that same factor.

For turbulent commercial pipe the usual implicit relation is Colebrook–White:

$$
\frac{1}{\sqrt{f}}=-2\log_{10}\!\left(\frac{\varepsilon/D}{3.7}+\frac{2.51}{\mathrm{Re}\sqrt{f}}\right)
$$

[eq.fluids.colebrook_idea] assumes fully developed turbulent pipe flow. \(\varepsilon\) is the absolute sand-grain roughness. The equation is implicit in \(f\); a short fixed-point iteration from a guess near 0.02 converges for ordinary water lines. The topic record names the harness tool `calculate_pressure_loss` for the pressure arithmetic once \(f\), \(L\), \(D\), \(\rho\), and \(V\) are in hand. The tool does not choose \(\varepsilon\) or the viscosity for you.

## A number you can recompute by hand

**Checkable example.** Cold water, \(\rho = 998\,\mathrm{kg/m^3}\), in a straight commercial-steel line. Take \(D = 50\,\mathrm{mm}\), \(L = 30\,\mathrm{m}\), \(V = 2.0\,\mathrm{m/s}\), and a Darcy factor \(f = 0.020\) (a round turbulent value used here as an assumption so the loss formula can be checked before the friction-factor iteration).

\(L/D = 600\).

\(\rho V^2/2 = 998 \times 4 / 2 = 1996\,\mathrm{Pa}\).

\(\Delta p = 0.020 \times 600 \times 1996 = 24.0\,\mathrm{kPa}\).

\(h_f = 0.020 \times 600 \times 4 / (2 \times 9.81) = 2.45\,\mathrm{m}\).

Check: \(24.0\,\mathrm{kPa} / (998 \times 9.81) = 2.45\,\mathrm{m}\). The two stored forms agree. What this number is not: the loss of a line that also contains two elbows and a check valve, and not the loss at a different speed. At 3 m/s the velocity head rises by \((3/2)^2 = 2.25\), and \(f\) itself changes slightly, so the pressure drop is a bit more than \(2.25 \times 24\,\mathrm{kPa}\).

## Putting Colebrook on that style of line

A second line, still water at \(\mu = 1.0 \times 10^{-3}\,\mathrm{Pa\cdot s}\) and \(\rho = 998\,\mathrm{kg/m^3}\): \(D = 100\,\mathrm{mm}\), \(L = 80\,\mathrm{m}\), \(V = 1.5\,\mathrm{m/s}\). Use a commonly tabulated roughness for commercial steel, \(\varepsilon = 0.045\,\mathrm{mm}\). That \(\varepsilon\) is a Moody-chart convention for new commercial steel, not a measurement of a tuberculated main.

\(\mathrm{Re}_D = 998 \times 1.5 \times 0.10 / 0.001 = 1.50 \times 10^{5}\).

\(\varepsilon/D = 0.00045\).

Iteration of [eq.fluids.colebrook_idea] lands on \(f \approx 0.0191\).

\(\Delta p = 0.0191 \times (80/0.10) \times 998 \times (1.5)^2 / 2 = 17.2\,\mathrm{kPa}\).

\(h_f = 1.76\,\mathrm{m}\).

If the steel is old and you only know that \(\varepsilon\) might be 0.2 mm instead of 0.045 mm, repeat the iteration before you freeze a pump head. Roughness uncertainty often swamps the difference between two explicit approximations to Colebrook.

## Laminar oil, where \(f\) is not 0.02

Fully developed laminar flow in a circular pipe uses \(f_D = 64/\mathrm{Re}_D\), discussed on [Pipe friction factor](topic.html?id=friction-factor). A hydraulic oil with \(\rho = 900\,\mathrm{kg/m^3}\) and \(\mu = 0.08\,\mathrm{Pa\cdot s}\) (a plausible order for an ISO VG 46 oil near room temperature, not at a hot operating point) flows at \(0.80\,\mathrm{m/s}\) in a 40 mm bore, \(L = 40\,\mathrm{m}\).

\(\mathrm{Re}_D = 900 \times 0.80 \times 0.040 / 0.08 = 360\), laminar.

\(f = 64/360 = 0.178\).

\(\Delta p = 0.178 \times (40/0.040) \times 900 \times 0.64 / 2 = 51.2\,\mathrm{kPa}\).

The velocity is modest and the pressure drop is already half a bar, because \(f\) is nearly ten times a turbulent water value. Copying \(f = 0.02\) from the water example would under-predict this loss by about a factor of nine. Viscosity at the coldest startup temperature belongs in the design case even when the running case is turbulent.

## Roughness values people actually type in

| Surface | \(\varepsilon\) often typed | \(\varepsilon/D\) for \(D = 100\,\mathrm{mm}\) | Role in Colebrook |
|---|---|---|---|
| Drawn tubing | 0.0015 mm | \(1.5\times10^{-5}\) | Almost smooth at moderate Re |
| Commercial steel, new | 0.045 mm | \(4.5\times10^{-4}\) | The worked example above |
| Galvanized steel | 0.15 mm | \(1.5\times10^{-3}\) | Roughness term often exceeds the viscous term |
| Cast iron | 0.26 mm | \(2.6\times10^{-3}\) | Typical new cast-iron tabulation |
| Concrete | 0.3–3 mm | 0.003–0.03 | Range is the point; the lining specification matters |
| Riveted or badly tuberculated | 1–3 mm and up | large | Colebrook’s sand-grain model is only a screen |

These are commonly tabulated equivalent sand-grain roughnesses for use with the Moody chart and with [eq.fluids.colebrook_idea]. They are not code minima and they are not the arithmetic average roughness \(R_a\) from a profilometer. A used cooling-water line can sit well above the “new commercial steel” row. When the loss sets a pump or a relief-valve inlet drop, measure \(\Delta p\) on the real line or bracket \(\varepsilon\).

At high Re the friction factor approaches a constant set by \(\varepsilon/D\) alone (fully rough regime). At moderate Re both terms inside the logarithm matter. In laminar flow, roughness does not appear: \(f = 64/\mathrm{Re}_D\) for a circular pipe, and Colebrook is the wrong equation.

## Non-circular ducts

Hydraulic diameter replaces \(D\) in many internal-flow correlations:

$$
D_h=\frac{4A}{P}
$$

[eq.fluids.hydraulic_diameter] defines \(D_h\) for the flow cross-section. \(A\) is the flowing area and \(P\) is the wetted perimeter. A circular pipe returns \(D_h = D\), so the circular formulas are consistent. A rectangular HVAC duct 200 mm by 100 mm, flowing full, has \(A = 0.020\,\mathrm{m^2}\), \(P = 0.60\,\mathrm{m}\), and \(D_h = 0.133\,\mathrm{m}\). Use that \(D_h\) as \(D\) in Reynolds number and in \(L/D\), and use a friction correlation that was actually built for rectangles or for \(D_h\). Dropping a circular Colebrook result onto a narrow annulus or a corrugated hose without a matching correlation is a common over-confident step. An open channel has a free surface, so the wetted perimeter omits the free surface; major loss there is often written with a Manning relation instead of Darcy–Weisbach. See [Open-channel flow](topic.html?id=open-channel-flow).

## How loss scales, and what that does to a pump

For a fixed \(f\), \(\Delta p\) scales with \(L\), with \(1/D\), with \(\rho\), and with \(V^2\). Because \(Q = VA\) and \(A \propto D^2\), a turbulent line at fixed flow has \(V \propto 1/D^2\) and \(\Delta p\) scales roughly like \(1/D^5\) times a slow change in \(f\). Halving a pipe diameter at the same volume flow multiplies velocity by 4 and the \(L/D\) factor by 2, so the \(V^2 (L/D)\) product rises by \(16 \times 2 = 32\) before \(f\) moves. That is why a “small” bore change dominates a system curve.

At fixed diameter, doubling the flow roughly quadruples a turbulent frictional head if \(f\) is nearly constant. The system curve \(H = H_\mathrm{static} + k Q^2\) is this fact written for the whole line, with fittings included in \(k\). The pump operating point is the intersection of that curve with the pump curve; see [Pump curves & operating point](topic.html?id=pump-curves). Raising \(f\) or \(L\) moves the intersection to lower flow and higher head.

Equivalent length is an alternative bookkeeping trick: a fitting with loss coefficient \(K\) is written as \(L_\mathrm{eq}/D = K/f\), then added to the straight length. It uses the same Darcy \(f\). Do not also add \(K V^2/(2g)\) for that same fitting. Minor-loss coefficients live in [Minor losses](topic.html?id=minor-losses).

## Developing flow, gas, and two-phase

The fully developed assumption means the velocity profile is no longer changing along \(L\). In the entrance of a turbulent pipe the excess loss is often on the order of a few tens of diameters of equivalent length (a typical laboratory range, not a universal addition). A 2 m instrument line may be mostly entrance. A 200 m transfer line is mostly fully developed, and the entrance correction is noise next to roughness uncertainty.

Gases with a large relative pressure drop change density along \(L\). [eq.fluids.darcy_weisbach_pressure] allows a reference density; it does not integrate a varying \(\rho\). If \(\Delta p\) is more than a few percent of the absolute inlet pressure, integrate in segments or use a compressible-duct relation. A 17 kPa drop on a 500 kPa absolute air line is a 3% density change and is often acceptable as a single segment. The same 17 kPa on a 30 kPa gauge blower duct is a large fraction of the absolute pressure and should be segmented.

Two-phase flow, non-Newtonian slurries, and pulsating pump discharge violate the Newtonian, fully developed, single-phase assumptions. Homogeneous two-phase screens exist; they are not these equations. A shear-thinning polymer solution can have a laminar-looking Reynolds number and a turbulent-looking pressure drop.

## Units to freeze before iterating

- \(D\) and \(\varepsilon\) in the same unit before you form \(\varepsilon/D\). An \(\varepsilon\) in millimetres over a \(D\) in metres is a factor-of-1000 error and will throw \(f\) into the fully rough plateau.
- \(V\) is bulk mean, \(Q/A\), using the internal area.
- \(\mu\) in Pa·s. Centipoise is \(10^{-3}\,\mathrm{Pa\cdot s}\). Water near 20 °C is about 1 cP.
- \(L\) along the pipe axis, not the horizontal run on a plot plan if the pipe rises. Friction uses the flow-path length; elevation is a separate \(\rho g \Delta z\) term in the energy balance, not part of \(h_f\).
- \(g = 9.81\,\mathrm{m/s^2}\) when you convert between \(\Delta p\) and metres. The head form already contains \(g\).

## Calculation sequence

1. Fix the fluid state. Record temperature and, for a gas, absolute pressure. Read \(\rho\) and \(\mu\).
2. Fix the bore \(D\) from the pipe schedule, not the nominal size. Compute \(A = \pi D^2/4\).
3. Convert the required mass or volume flow into bulk velocity \(V = \dot{m}/(\rho A)\) or \(V = Q/A\).
4. Compute \(\mathrm{Re}_D\) with [eq.fluids.reynolds_number_pipe].
5. If \(\mathrm{Re}_D\) is clearly laminar (circular pipe, below about 2300), set \(f = 64/\mathrm{Re}_D\).
6. If \(\mathrm{Re}_D\) is clearly turbulent, choose \(\varepsilon\), form \(\varepsilon/D\), and solve [eq.fluids.colebrook_idea].
7. If \(\mathrm{Re}_D\) is between about 2300 and 4000, compute both neighbors and treat \(f\) as uncertain.
8. Compute \(\Delta p\) from [eq.fluids.darcy_weisbach_pressure] and \(h_f\) from [eq.fluids.friction_factor_darcy]. They must agree through \(\rho g\).
9. Add elevation \(\rho g \Delta z\) and minor losses. Do not fold elevation into \(L\).
10. Repeat at the cold and hot property cases if viscosity moves \(f\).
11. If \(\Delta p\) is a large fraction of absolute pressure, split the pipe into segments and update \(\rho\).
12. Report \(f\), \(\mathrm{Re}_D\), \(\varepsilon\), and \(D\) beside the answer so the next person can audit it.

## Sensitivity worth doing before you buy the pump

Using the 100 mm, 80 m, 1.5 m/s water line (\(f \approx 0.019\), \(\Delta p \approx 17\,\mathrm{kPa}\)):

| Change, one at a time | Approximate effect on frictional \(\Delta p\) | Why |
|---|---|---|
| \(V\) from 1.5 to 1.8 m/s | Rises by about \((1.8/1.5)^2 \approx 1.44\), to roughly 25 kPa | \(V^2\), with a small extra move in \(f\) |
| \(D\) from 100 to 80 mm at the same \(Q\) | Several times higher | \(V\) rises as \(1/D^2\) and \(L/D\) rises |
| \(\varepsilon\) from 0.045 to 0.2 mm | A noticeable increase after re-solving Colebrook | Roughness term in the logarithm |
| Water at 50 °C instead of 20 °C | Small turbulent change | \(\mu\) drops, Re rises, \(f\) falls slightly |
| Same geometry, laminar oil | Not a small change | \(f = 64/\mathrm{Re}\), as in the oil example |

The diameter row is the one that usually pays for itself. The roughness row is the one that usually explains why a commissioned line misses the spreadsheet.

## Failure modes

- Using a Fanning \(f\) in a Darcy formula, which understates loss by a factor of four.
- Applying Colebrook below \(\mathrm{Re}_D \approx 2300\). Use \(64/\mathrm{Re}_D\) for circular laminar flow.
- Treating nominal pipe size as \(D\). Schedule 40 and Schedule 80 of the same NPS do not share a bore.
- Adding fitting losses twice, once as \(K\) and once as \(L_\mathrm{eq}\).
- Evaluating properties at the wrong temperature, especially oil at startup or water near freezing, where viscosity climbs.
- Quoting \(h_f\) in metres of water for a fluid that is not water, then reading a pump curve that was built in metres of fluid. State the fluid on the head.
- Using the equation on a pipe that is not full. Part-full gravity drains are open-channel problems.

A calculated \(\Delta p\) smaller than the elevation change on a rising line is a hint to look at static head before you resize the pipe. Friction is not the only term between two pressures.

## Limits and links

[eq.fluids.darcy_weisbach_pressure] and [eq.fluids.friction_factor_darcy] are the major-loss formulas in pressure and in head. [eq.fluids.colebrook_idea] supplies turbulent \(f\). [eq.fluids.reynolds_number_pipe] picks the regime and enters Colebrook. [eq.fluids.hydraulic_diameter] extends the length scale beyond a round bore when the correlation allows it.

Regime boundaries and the laminar formula are developed in [Reynolds number](topic.html?id=reynolds-number) and [Pipe friction factor](topic.html?id=friction-factor). The mechanical-energy balance that hosts \(h_f\) starts from [Bernoulli equation](topic.html?id=bernoulli). Component losses sit in [Minor losses](topic.html?id=minor-losses).
