---
id: bernoulli
title: Bernoulli equation
domain: Mechanical
status: outline
path: articles/bernoulli.html
blurb: Mechanical energy along a streamline; extended form with losses.
tags:
- fluids
- energy
methodologies:
- conservation-laws
equations:
- eq.fluids.bernoulli
- eq.mech.kinetic_energy
- eq.fluids.pitot
- eq.fluids.torricelli
- eq.fluids.orifice_flow
- eq.fluids.venturi
- eq.fluids.orifice_cd
citations:
- cite.wikidata-bernoulli
requires:
- continuity-equation
- hydrostatics
- integrals
sources:
- title: NASA Glenn — Bernoulli’s equation
  url: https://www.grc.nasa.gov/www/k-12/airplane/bern.html
  note: Intro
- title: Wikipedia — Bernoulli's principle
  url: https://en.wikipedia.org/wiki/Bernoulli%27s_principle
  note: Caveats + refs
- title: MIT OCW — Fluid mechanics
  url: https://ocw.mit.edu/search/?q=bernoulli
  note: Course materials
---

# Bernoulli equation

Bernoulli’s equation answers a mechanical-energy question along a streamline: how static pressure, speed, and elevation trade with one another when density is constant and friction and shaft work are negligible. It is the tool behind a pitot reading, an ideal tank nozzle, and the ideal pressure drop of a venturi. It is the wrong tool for a long pipe, a pump, a shock, or a gas whose density changes by more than a few percent.

The stored statement is energy per unit mass:

$$
\frac{v^{2}}{2} + \Psi + \frac{p}{\rho} = C
$$

[eq.fluids.bernoulli] holds for steady, incompressible, inviscid flow along a streamline (the irrotational form can share one constant across streamlines, and that extension needs its own justification). \(v\) is speed, \(p\) is static pressure, \(\rho\) is density, and \(C\) is the Bernoulli constant in J/kg. \(\Psi\) is the body-force potential per unit mass. Near Earth, with constant \(g\) and \(z\) positive upward, \(\Psi = g z\). Dividing the whole equation by \(g\) rewrites it as head in metres: velocity head, elevation head, and pressure head.

Particle kinetic energy is a neighbor, not a substitute derivation. [eq.mech.kinetic_energy] is \(T = \tfrac{1}{2} m v^{2}\) for a point mass or for translation of a mass center, non-relativistic, with no rotational term. Divide that expression by mass and the specific kinetic energy \(v^2/2\) appears as the first term of [eq.fluids.bernoulli]. The particle law does not know about pressure work or a free surface.

## What each term is doing

| Term | SI unit | Physical reading | Typical size in plant water lines |
|---|---|---|---|
| \(v^2/2\) | J/kg | Specific kinetic energy | 0.5–5 J/kg at 1–3 m/s (a common cold-water velocity band) |
| \(g z\) | J/kg | Specific potential energy | 10–100 J/kg for a few metres to about 10 m of elevation |
| \(p/\rho\) | J/kg | Pressure work per mass | 100 J/kg is 100 kPa on water near 1000 kg/m³, about 1 bar |
| \(C\) | J/kg | Constant on that streamline | Set by a known end state, often a free surface or a stagnation point |

The table’s velocity band is a piping guideline used to limit noise, erosion, and friction, not a property of the equation. Elevation dominates when speeds are a few metres per second and the pipe rises by metres. Kinetic energy dominates in a nozzle or a venturi throat. Pressure is the term a gauge actually sees.

A useful rearrangement between two points on the same streamline, with \(\Psi = gz\), is

\(p_1/\rho + v_1^2/2 + g z_1 = p_2/\rho + v_2^2/2 + g z_2\).

That line is [eq.fluids.bernoulli] written twice. It assumes the same density at both points and no loss or machine work between them.

## Static pressure versus stagnation pressure

Static pressure is what a tap flush with the wall measures. Stagnation pressure is what a tap facing the oncoming stream measures after the fluid has been brought to rest isentropically and without friction. For constant density their difference fixes speed:

$$
V=\sqrt{\frac{2(p_0-p)}{\rho}}
$$

[eq.fluids.pitot] assumes incompressible Bernoulli along the streamline from the free stream to the stagnation point, with negligible losses. \(p_0\) is stagnation pressure and \(p\) is static pressure. The density must be the flowing density. Using air density on a water probe, or gauge pressure inconsistently on only one port, ruins the square root.

**Checkable example.** A water probe at 20 °C reads \(p_0 - p = 5.00\,\mathrm{kPa}\). Take \(\rho = 998\,\mathrm{kg/m^3}\).

\(V = \sqrt{2 \times 5000 / 998} = \sqrt{10.02} = 3.17\,\mathrm{m/s}\).

The same 5 kPa on air at \(\rho = 1.20\,\mathrm{kg/m^3}\) would be \(\sqrt{2 \times 5000 / 1.20} = 91\,\mathrm{m/s}\). The instrument hardware may be identical; the density is not. At 91 m/s, air’s Mach number is no longer small (sound speed near 340 m/s), so the incompressible pitot formula is the wrong model and a compressible recovery relation is required. The 3.17 m/s water result is inside the incompressible assumption: dynamic pressure is 5 kPa against an absolute static pressure of order 100 kPa.

Velocity head for that water reading is \(V^2/(2g) = 10.02 / 19.62 = 0.51\,\mathrm{m}\). A 5 kPa signal is about half a metre of water. Small manometer errors become large speed errors because speed depends on the square root.

## Ideal efflux from a tank

$$
V=\sqrt{2 g h}
$$

[eq.fluids.torricelli] is the ideal speed of a jet leaving a tank when the free surface and the jet are both at atmospheric pressure, the surface velocity is negligible, and Bernoulli applies from surface to vena contracta with no loss. It is hydrostatics’ neighbor in the sense that \(h\) is a depth, but the result is a speed, which hydrostatics does not provide. The derivation is Bernoulli, not a static force balance: the pressure term cancels because both ends are atmospheric, and \(v^2/2 = g h\).

For \(h = 2.00\,\mathrm{m}\) and \(g = 9.81\,\mathrm{m/s^2}\), \(V = \sqrt{39.24} = 6.26\,\mathrm{m/s}\). The ideal volume flow is that speed times the jet area, not times the hole area cut in the wall. Real jets contract and lose energy, which is why a discharge coefficient multiplies an orifice formula.

A 5 m/s ideal jet needs \(h = V^2/(2g) = 25/19.62 = 1.27\,\mathrm{m}\). Doubling the desired speed requires four times the head. That square is the whole content of Torricelli.

## Venturi meters

Along an ideal venturi, elevation change is usually negligible and Bernoulli reduces to an exchange of pressure and speed:

$$
p_1-p_2=\frac{1}{2}\rho(V_2^{2}-V_1^{2})
$$

[eq.fluids.venturi] assumes a steady, inviscid, incompressible streamline. It does not contain the area ratio. Areas enter through mass conservation: for constant density, \(A_1 V_1 = A_2 V_2\), which is the continuity step in [Continuity equation](topic.html?id=continuity-equation). Measure or compute both speeds, then apply the pressure relation.

Worked venturi. Water, \(\rho = 998\,\mathrm{kg/m^3}\), upstream speed \(V_1 = 1.50\,\mathrm{m/s}\) in a 100 mm bore, throat bore 50 mm. Area ratio is 4, so \(V_2 = 6.00\,\mathrm{m/s}\).

\(p_1 - p_2 = 0.5 \times 998 \times (36 - 2.25) = 16.8\,\mathrm{kPa}\).

That 16.8 kPa is the ideal static-pressure difference. A real venturi recovers most of the throat velocity head in the diffuser but not all of it; the discharge coefficient of a well-made venturi is often in the range 0.98–0.995 at high Reynolds number (typical meter practice, not a universal constant). Using 1.00 is an upper bound on flow for a given \(\Delta p\). The unrecovered loss is much smaller than a sharp orifice, which is why venturis are chosen when pumping power matters.

If the same geometry carried air at 1.20 kg/m³ and the same speeds, the ideal \(\Delta p\) would fall by the density ratio to about 20 Pa. A water calibration curve cannot be copied onto a gas meter without rebuilding the density term and checking Mach number in the throat.

## Orifices and the discharge coefficient

A sharp orifice is a deliberate loss plus a contraction. The ideal inviscid volume flow through area \(A\) for a pressure drop \(\Delta p\) is \(A\sqrt{2\Delta p/\rho}\). Real flow is smaller:

$$
Q=C_d A\sqrt{2\Delta p/\rho}
$$

[eq.fluids.orifice_flow] assumes incompressible flow and an empirical discharge coefficient \(C_d\). The definition of that coefficient is

$$
C_d=\frac{Q_{\mathrm{actual}}}{Q_{\mathrm{ideal}}}
$$

[eq.fluids.orifice_cd] is a ratio against a stated ideal reference. It is not a fluid property. For a sharp-edged concentric orifice at high Reynolds number, \(C_d\) is often near 0.60–0.65 when \(A\) is the geometric hole area (typical textbook and meter values; the precise number depends on beta ratio, tap location, and Reynolds number). A rounded nozzle can sit near 0.95–0.99. Quoting “0.62” without the area convention and the Reynolds number is how meter calculations drift by tens of percent.

Worked orifice. Sharp hole, diameter 25.0 mm, so \(A = \pi (0.0125)^2 = 4.91 \times 10^{-4}\,\mathrm{m^2}\). Water, \(\Delta p = 50\,\mathrm{kPa}\), \(\rho = 998\,\mathrm{kg/m^3}\), \(C_d = 0.62\) referred to the hole area.

\(\sqrt{2\Delta p/\rho} = \sqrt{100.2} = 10.0\,\mathrm{m/s}\).

\(Q = 0.62 \times 4.91 \times 10^{-4} \times 10.0 = 3.05 \times 10^{-3}\,\mathrm{m^3/s} = 3.05\,\mathrm{L/s}\).

If the true \(C_d\) is 0.68 because the edge is worn, the flow is 3.34 L/s at the same \(\Delta p\), about 10% higher. The square-root formula will not reveal that; only a calibration or a geometry note will. At low Reynolds number (small holes, viscous oils) \(C_d\) falls and becomes rate-dependent. An oil at 50 mPa·s through this hole is outside the 0.62 water habit.

Torricelli is the special case of an orifice from a tank with \(\Delta p = \rho g h\) and \(C_d\) applied afterward. Ideal speed 6.26 m/s at 2 m head times \(C_d = 0.62\) is an estimated jet speed of about 3.9 m/s only if \(C_d\) is defined on velocity rather than on flow; keep the definition in [eq.fluids.orifice_cd] tied to volume flow so area and contraction stay inside \(C_d\).

## A pipe rise that Bernoulli can still treat

Short, smooth runs are sometimes close enough to inviscid that Bernoulli plus continuity gives a useful pressure budget. Water at \(\rho = 998\,\mathrm{kg/m^3}\) enters a smooth riser at 1.0 m/s and leaves at 3.0 m/s after a 2.0 m elevation gain, with no pump and negligible friction.

\(p_2 - p_1 = \rho\left[(v_1^2 - v_2^2)/2 - g \Delta z\right] = 998 \times [(1 - 9)/2 - 9.81 \times 2] = -23.6\,\mathrm{kPa}\).

About 19.6 kPa of that drop is elevation (\(\rho g \times 2\)) and about 4.0 kPa is the speed change. A gauge that falls by much more than 24 kPa on this short riser is reporting friction, a partly closed valve, or a density you did not intend. A long riser of hundreds of diameters belongs to the Darcy–Weisbach budget in [Darcy–Weisbach equation](topic.html?id=darcy-weisbach), which puts friction back in on purpose. Bernoulli’s \(C\) is not constant once friction is large. The engineering extension adds a loss head and a pump head between the two states; that extension is standard pipe hydraulics and is not what [eq.fluids.bernoulli] stores.

## Numbers worth memorizing as scale, not as code

| Situation | Evaluation | Result | Basis |
|---|---|---|---|
| Water at 2 m/s | \(\rho V^2/2\) | 2.0 kPa (0.20 m) | \(\rho = 998\,\mathrm{kg/m^3}\) |
| Water at 10 m/s (nozzle, not a supply main) | \(\rho V^2/2\) | 50 kPa (5.1 m) | Same density |
| Air at 10 m/s | \(\rho V^2/2\) | 60 Pa | \(\rho = 1.20\,\mathrm{kg/m^3}\), incompressible screen |
| Air at 100 m/s | \(\rho V^2/2\) | 6.0 kPa | Same; check Mach before believing it |
| Water column, 1 m | \(\rho g h\) | 9.8 kPa | Hydrostatic, constant density |
| Ideal jet, 4 m head | \(\sqrt{2gh}\) | 8.9 m/s | Torricelli, \(C_d = 1\) |

Dynamic pressure in a water main is usually a small fraction of the static gauge pressure (often 200–600 kPa in building services). In a ventilation duct the velocity pressure can be a large fraction of the fan pressure. The equation is the same; the term that matters changes.

## Where the constant-density assumption breaks

Bernoulli as stored uses one \(\rho\). A 5% density change is a common engineering screen for “incompressible enough,” matched to low-Mach gas flow: at Mach 0.3 the isentropic stagnation-to-static density ratio for air is about 1.05. Above that, pitot and venturi reductions need compressible relations and the ideal-gas sound speed. See [Introduction to compressible flow](topic.html?id=compressible-flow-intro) and [Ideal gas model](topic.html?id=ideal-gas).

Liquids are not immune. A cavitating vena contracta locally becomes two-phase, density collapses, and the single-\(\rho\) square root over-predicts flow. If the throat static pressure falls to vapor pressure, stop and check NPSH or the orifice pressure recovery. Hot water near 80–100 °C has vapor pressure of tens to about 100 kPa, so a modest acceleration can cavitate even when the supply gauge looks healthy.

Unsteady flow, rotating frames, and shaft work are outside the stored assumptions. A pump increases \(C\) on purpose. A turbine decreases it and extracts shaft work. Friction decreases mechanical energy continuously along a pipe; the thermal energy rises, which Bernoulli does not track. For that bookkeeping use [First law of thermodynamics](topic.html?id=first-law-thermo).

## Reading a differential manometer on a meter

A mercury manometer is still the picture in many lab write-ups. A 100 mm column of mercury at a typical density of 13 600 kg/m³ is \(\rho g h = 13600 \times 9.81 \times 0.100 = 13.3\,\mathrm{kPa}\). On the venturi example above, 16.8 kPa is a mercury column of \(16840 / (13600 \times 9.81) = 0.126\,\mathrm{m}\), about 126 mm. The same \(\Delta p\) on a water manometer is \(16840 / (998 \times 9.81) = 1.72\,\mathrm{m}\). Meter range is chosen so the column or the transmitter sits in a readable part of its scale; a 2 kPa water velocity head is a 0.2 m water column and a poor match to a 0–10 bar gauge.

Uncertainty propagates through the square root. If \(\Delta p\) is known to ±2% and density to ±1%, ideal speed is uncertain by roughly half of 2% plus half of 1%, about ±1.5%, before alignment and \(C_d\) error. Flow through an orifice inherits that speed uncertainty plus the uncertainty in \(C_d\) and in hole diameter (area goes with diameter squared, so a 1% diameter error is about a 2% flow error). Reporting \(Q\) to four significant figures from \(C_d = 0.62\) overstates what was measured.

Install notes that protect the assumptions: enough straight pipe upstream for the velocity profile the coefficient was fitted to (often tens of diameters for an orifice, fewer for a venturi; follow the meter standard, not a guess), a full pipe, pressure taps at the stations the \(C_d\) expects, and a density evaluated at the flowing temperature. A water meter at 80 °C (\(\rho\) near 970 kg/m³) read with a 998 kg/m³ constant is about 1.5% high on \(\sqrt{1/\rho}\) and wrong on mass flow by the full density ratio.

## Failure modes

- Applying one \(C\) across streamlines that do not share the same upstream total pressure (a wake behind a strut, two inlets at different reservoir levels).
- Using gauge pressure at one point and absolute pressure at the other.
- Forgetting that a pitot-static probe aligned off-axis reads a low \(\Delta p\) and therefore a low speed. Yaw errors of 10–15° can matter before the formula itself is wrong.
- Taking \(A\) in the orifice law as the pipe area when \(C_d\) was fitted to the hole area.
- Ignoring elevation on a “horizontal” line that actually rises 3 m: that is 29 kPa of water, larger than many velocity heads.
- Using Bernoulli to explain lift on a real airfoil without a Kutta condition, viscosity, and circulation. The streamline energy statement does not by itself choose the lift.
- Treating a fire-hose nozzle and a 2 km pipeline with the same inviscid balance. The nozzle is a Bernoulli device with a \(C_d\); the pipeline is a friction device.

Cavitation, gas entrainment, and a partially filled pipe (open-channel behavior) each violate the filled, constant-density streamline the algebra assumes. If the pipe is not full, the pressure is atmospheric at the free surface and the right model is open-channel hydraulics; see [Open-channel flow](topic.html?id=open-channel-flow).

## Sign and datum habits

Elevation \(z\) needs one datum. Switching the datum between points adds a constant to both sides only if both \(z\) values move by the same amount. Pressure must be either all gauge or all absolute; atmospheric pressure cancels in a difference and must be written once if one boundary is a free surface open to atmosphere and the other is absolute. Speed is the magnitude along the streamline. A reverse-flow region averaged into a single \(v\) hides the fact that Bernoulli’s constant is not shared by every filament in a separated zone.

## Limits and links

[eq.fluids.bernoulli] is a steady, constant-density, inviscid streamline balance. Pitot, Torricelli, venturi, and the ideal part of an orifice are special cases. [eq.fluids.orifice_cd] puts the empirical correction back in. [eq.mech.kinetic_energy] is the particle energy that matches the \(v^2/2\) term only after dividing by mass.

Static fluids, where \(v = 0\), reduce toward hydrostatics; use [Hydrostatics](topic.html?id=hydrostatics) for depth and manometers. Area changes that set the speeds come from [Continuity equation](topic.html?id=continuity-equation). Friction that breaks the constant \(C\) is in [Darcy–Weisbach equation](topic.html?id=darcy-weisbach) and [Minor losses](topic.html?id=minor-losses).
