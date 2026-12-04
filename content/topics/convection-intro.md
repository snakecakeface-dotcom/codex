---
id: convection-intro
title: Introduction to convection
domain: Chemical
status: outline
blurb: Interpret convective heat transfer through a surface coefficient and fluid
  flow.
tags:
- heat
- convection
methodologies:
- continuum-fields
- transport-phenomena
requires:
- fourier-conduction
- reynolds-number
equations:
- eq.heat.convection_newton
- eq.heat.newton_cooling
- eq.heat.nusselt_number
- eq.heat.grashof_number
- eq.heat.rayleigh_number
- eq.heat.fourier_number_transient
- eq.heat.nusselt_flat_plate
citations:
- cite.mechchem-doe-heat-transfer
---

# Introduction to convection

Convection is heat transfer between a surface and a fluid that is moving or mixing. This article answers how to write the surface rate, what the coefficient \(h\) actually depends on, how forced flow and buoyancy are distinguished, how the Nusselt, Grashof, and Rayleigh numbers organize that dependence, and when a solid can be treated as spatially uniform while the fluid sets the cooling time. The coefficient is the engineering summary of a boundary layer. It is not a substitute for choosing the right geometry and regime.

Fluid next to the wall is dragged toward the wall temperature. Conduction crosses that thin layer; motion replaces the fluid in it. Turbulent mixing thins the layer that conduction must cross, which is why a turbulent coefficient is often larger than a laminar one in the same geometry. The DOE heat-transfer discussion is the basis for that qualitative statement. The number still has to come from a measurement or from a correlation whose range you can name.

## Two statements of Newton’s law

The surface heat rate, positive from the surface into the fluid, is

$$
\dot{Q}=hA(T_s-T_b)
$$

[eq.heat.convection_newton] uses a representative coefficient and representative surface and bulk temperatures. \(A\) is the area that is actually wetted by that description. \(T_b\) is the bulk temperature chosen for the configuration: a cross-section energy average in internal flow, a free-stream temperature in external flow, and commonly the saturation temperature for boiling or condensation.

The same idea written as a flux is

$$
q''=h(T_s-T_{\infty})
$$

[eq.heat.newton_cooling] is the local flux form, with \(T_{\infty}\) the fluid temperature the correlation used. Multiply by the area only when \(h\), \(T_s\), and the fluid temperature are fair averages over that area. A leading-edge spike and a trailing-edge value do not share one \(h\) just because the fluid has one name.

Both records are linear in the temperature difference. That linearity is the definition of \(h\) for the stated configuration. It holds for single-phase forced and natural convection when properties are evaluated where the correlation says. Boiling and condensation can still be written with an effective \(h\), and that \(h\) often depends strongly on the heat flux or the wall superheat. Carrying a single-phase water value into a boiling tube misstates the mechanism.

## What the coefficient depends on

\(h\) is fixed once you fix geometry, flow regime, fluid properties, surface condition, and the thermal boundary condition. Change any of those and the old number is a guess.

- **Geometry.** A flat plate in parallel flow, a tube interior, a cylinder in crossflow, and a heated enclosure develop different boundary layers. A coefficient measured on one of them does not travel with the fluid.
- **Regime.** Laminar, transitional, and turbulent forced flow, and laminar versus turbulent natural convection, use different correlations. The Reynolds or Rayleigh number decides which sheet you are on.
- **Properties.** Viscosity, conductivity, and Prandtl number enter the correlation. For oils and water near room temperature, viscosity moves enough with temperature that the property temperature (bulk, film, or wall) is part of the result.
- **Boundary condition.** An isothermal wall and a uniform-heat-flux wall produce different local coefficients in developing flow. Use the condition the correlation was built for.
- **Surface.** Roughness, fins, and boiling cavities change \(h\). A smooth-tube correlation is the smooth-tube case.

Report \(h\) with its area basis, the temperature difference it multiplies, and the correlation or test it came from. A bare “\(h = 500\)” cannot be audited.

## Nusselt number

$$
\mathrm{Nu}=\frac{h L}{k}
$$

[eq.heat.nusselt_number] compares convection with conduction across the same length \(L\) in a fluid of conductivity \(k\). The length and the conductivity have to be the ones in the definition you are inverting. For a pipe, \(L\) is the inside diameter and \(k\) is the fluid conductivity, so \(h = \mathrm{Nu}\, k / D\). Using the wall conductivity here produces a nonsense coefficient. The Biot number, which uses the solid conductivity, is a different ratio and answers a different question (whether the solid is lumped).

A Nusselt number of order 1 means convection is comparable to pure conduction across \(L\). Turbulent pipe flow often has \(\mathrm{Nu}_D\) of order \(10^2\), which is why internal water coefficients reach thousands of W/(m²·K). The translation from Nu to \(h\) is arithmetic. The judgment is whether that Nu applies.

## Forced flow and one laminar plate result

Forced convection is driven by a pump, a fan, a moving belt, or any imposed velocity. The Reynolds number is the regime marker; its pipe form is discussed with [Reynolds number](topic.html?id=reynolds-number).

For local laminar forced convection on an isothermal flat plate, at constant properties and for Prandtl numbers of about 0.6 and higher,

$$
\mathrm{Nu}_x=0.332\,\mathrm{Re}_x^{1/2}\mathrm{Pr}^{1/3}
$$

[eq.heat.nusselt_flat_plate] is a local value at station \(x\) measured from the leading edge. It is a laminar boundary-layer result. It stops applying when the local Reynolds number leaves the laminar range. A usual engineering marker for the start of transition on a flat plate is \(\mathrm{Re}_x\) of order \(5\times 10^{5}\), and that marker itself moves with free-stream turbulence and surface roughness. The formula is also the isothermal-wall, constant-property case. A uniform heat flux, a strongly heated gas with large property variation, or a liquid metal with Prandtl number far below 0.6 needs its own relation.

The record is local. An energy balance on a whole plate needs the average coefficient over the heated length, which for this particular local result is twice the local value at \(x = L\) when heating starts at the leading edge. That factor is the integral of this one correlation. It is not a license to double an arbitrary Nu.

**Plate check.** Air near 300 K with \(\nu = 1.5\times 10^{-5}\ \mathrm{m^2/s}\), \(\mathrm{Pr} = 0.7\), and \(k = 0.026\ \mathrm{W/(m\cdot K)}\), flowing at \(1.5\ \mathrm{m/s}\) over a plate, has \(\mathrm{Re}_x = 1.5\times 0.10 / 1.5\times 10^{-5} = 1.0\times 10^{4}\) at \(x = 0.10\ \mathrm{m}\). Then

- \(\mathrm{Re}_x^{1/2} = 100\),
- \(\mathrm{Pr}^{1/3} \approx 0.89\),
- \(\mathrm{Nu}_x = 0.332\times 100\times 0.89 = 29.5\),
- \(h_x = 29.5\times 0.026 / 0.10 = 7.7\ \mathrm{W/(m^2\cdot K)}\).

That is a laminar, local, air-side coefficient. It is the right order for a gentle external air flow and the wrong order for water in a tube.

## Natural convection: Grashof and Rayleigh

Natural convection is driven by buoyancy when density depends on temperature. The Grashof number groups buoyancy against viscous force:

$$
\mathrm{Gr}=\frac{g\beta\Delta T L^{3}}{\nu^{2}}
$$

[eq.heat.grashof_number] uses a Boussinesq-style property grouping: density variations are kept in the buoyancy term and treated as constant elsewhere. \(\beta\) is the volumetric expansion coefficient. For an ideal gas at film temperature \(T_f\) in kelvin, \(\beta \approx 1/T_f\). \(\Delta T\) is the temperature difference that drives the motion, and \(L\) is the vertical or other characteristic length in the correlation you will eventually use. \(\nu\) is the kinematic viscosity at the same reference state.

The Rayleigh number multiplies that group by the Prandtl number:

$$
\mathrm{Ra}=\mathrm{Gr}\,\mathrm{Pr}
$$

[eq.heat.rayleigh_number] is defined from Gr and Pr at one reference state. Natural-convection correlations are usually written as \(\mathrm{Nu}(\mathrm{Ra}, \mathrm{Pr})\) or \(\mathrm{Nu}(\mathrm{Ra})\) for a stated geometry. This page records the groups. It does not record a universal Nu–Ra formula. A vertical plate, a horizontal cylinder, and an enclosure each have their own relation and their own transition Rayleigh number.

**Buoyancy check.** Air, \(L = 0.30\ \mathrm{m}\), \(\Delta T = 20\ \mathrm{K}\), \(\beta = 1/300\ \mathrm{K^{-1}}\), \(\nu = 1.5\times 10^{-5}\ \mathrm{m^2/s}\), \(g = 9.81\ \mathrm{m/s^2}\):

- \(L^3 = 0.027\ \mathrm{m^3}\),
- \(\mathrm{Gr} = 9.81\times (1/300)\times 20\times 0.027 / (1.5\times 10^{-5})^{2} = 7.85\times 10^{7}\),
- \(\mathrm{Ra} = 7.85\times 10^{7}\times 0.7 = 5.5\times 10^{7}\).

For a vertical plate in air, transition is often cited near \(\mathrm{Ra} \sim 10^{9}\). This case is still on the laminar side of that marker. Quoting a turbulent natural-convection correlation here would be the wrong regime.

When a forced velocity is also present, compare buoyancy with inertia. On this same plate, \(\mathrm{Gr}/\mathrm{Re}_L^{2} \sim 1\) near \(V \approx 0.4\ \mathrm{m/s}\). Well above that speed, forced flow dominates the boundary layer. Well below it, buoyancy dominates. Around it, a pure forced or pure natural correlation misses the mixed regime. \(\mathrm{Gr}/\mathrm{Re}^{2}\) is a scaling test, not one of the stored equations.

## Lumped solid cooled by the fluid

If the solid is nearly uniform in temperature, the surface coefficient sets an exponential approach to the fluid temperature:

$$
\frac{T-T_{\infty}}{T_i-T_{\infty}}=e^{-(hA/(\rho V c))t}
$$

[eq.heat.fourier_number_transient] is that lumped-capacitance result. The record’s assumptions require a spatially uniform solid temperature, the usual \(\mathrm{Bi}\ll 1\) statement. The identifier reads like a Fourier number; the stored formula is this exponential. The Fourier number \(\alpha t/L^{2}\) is a different dimensionless time and is not this equation.

The time constant is \(\rho V c /(h A)\). Metals in air often satisfy the uniform-temperature assumption because internal conduction is fast relative to the weak surface resistance. A plastic part, or the same metal in boiling water, often does not. Check the Biot number with the solid conductivity before using the exponential. The screening rule and the resistance network are on [Thermal resistance networks](topic.html?id=thermal-resistance).

## Bulk temperature, film temperature, and a reporting checklist

The fluid temperature in Newton’s law is part of the definition of \(h\).

| Flow | Temperature that multiplies \(h\) | Property temperature |
|---|---|---|
| Internal forced flow | bulk mean, \(T_b(x)\), from an energy balance on the fluid that has already been heated | often the local bulk, sometimes with a wall-viscosity correction |
| External forced flow | free stream \(T_{\infty}\) | often the film temperature \((T_s+T_{\infty})/2\) |
| Natural convection | ambient fluid far from the plume | film temperature; \(\beta = 1/T_f\) for an ideal gas, \(T_f\) in kelvin |
| Boiling or condensation | saturation temperature at the local pressure | liquid or two-phase properties, as the correlation states |

A film temperature is a property-evaluation convention. It does not replace \(T_b\) or \(T_{\infty}\) inside [eq.heat.convection_newton]. Using \(T_{\mathrm{film}}\) as the fluid temperature in Newton’s law double-counts the wall temperature and cuts the driving difference roughly in half.

Before a coefficient goes into a datasheet or a model, record:

1. Geometry and orientation (vertical plate, horizontal tube, internal diameter).
2. Forced, natural, or mixed, with the Reynolds or Rayleigh number written out.
3. The correlation name and the Re, Pr, and \(L/D\) window it claims.
4. Where properties were evaluated, and the numeric \(k\), \(\nu\), and \(\mathrm{Pr}\).
5. Local versus average \(h\), and the length that average covers.
6. The area that will multiply \(h\): bare, wetted, or finned, and any fin efficiency.
7. Whether radiation was left beside this \(h\) or was incorrectly folded into it.
8. The Biot number of the solid if someone will treat the metal temperature as uniform.

Turbulent thermal entry on a pipe is often on the order of 10–20 diameters in engineering references. A fully developed Nu applied to a heater only a few diameters long is a low estimate of the average coefficient. Use a developing-flow relation when \(L/D\) is in that entry band, and say so.

## Lumped-metal check beside the air coefficient

Take an aluminum cube, 20 mm on a side, cooling in air. \(\rho = 2700\ \mathrm{kg/m^3}\), \(c = 900\ \mathrm{J/(kg\cdot K)}\), \(k = 200\ \mathrm{W/(m\cdot K)}\), \(h = 20\ \mathrm{W/(m^2\cdot K)}\), \(T_i = 80^\circ\mathrm{C}\), \(T_{\infty} = 20^\circ\mathrm{C}\).

- Volume \(V = 8.0\times 10^{-6}\ \mathrm{m^3}\), area \(A = 2.4\times 10^{-3}\ \mathrm{m^2}\), so \(L_c = V/A = 3.3\ \mathrm{mm}\).
- \(\mathrm{Bi} = h L_c / k = 20\times 0.0033/200 = 3\times 10^{-4}\). The solid is uniform. The exponential in [eq.heat.fourier_number_transient] applies.
- Time constant \(\rho V c /(h A) = 2700\times 8.0\times 10^{-6}\times 900 / (20\times 2.4\times 10^{-3}) = 405\ \mathrm{s}\).
- At \(t = 405\ \mathrm{s}\), \((T-20)/(80-20) = e^{-1} = 0.368\), so \(T = 42^\circ\mathrm{C}\).

The same cube quenched in water at \(h = 2000\ \mathrm{W/(m^2\cdot K)}\) has \(\mathrm{Bi} \approx 0.03\), still under the usual 0.1 screen, but the time constant falls by the factor \(2000/20 = 100\), to about 4 s. The coefficient, not the metal inventory, set that change.

## Orders of magnitude for h

These bands are single-phase and two-phase textbook orders for ordinary surfaces near ambient or modest process temperatures. A design value comes from a named correlation or a test.

| Situation | \(h\), W/(m²·K) | Basis |
|---|---|---|
| Air, free convection, room-scale surfaces | 2–25 | \(\Delta T\) of tens of kelvin, metre-scale plates |
| Air, forced, fans and ducts | 10–200 | a few metres per second; the plate check above is at the low end |
| Oil, forced | 50–1,500 | higher viscosity and lower conductivity than water |
| Water, forced, inside tubes | 300–20,000 | turbulent pipe flow; rises with velocity |
| Water, nucleate boiling | \(10^{3}\)–\(10^{5}\) | effective coefficient; depends on flux and surface |
| Steam, film condensation | \(5\times 10^{3}\)–\(10^{5}\) | clean film on a practical surface; noncondensables cut it |

The laminar air example at \(7.7\ \mathrm{W/(m^2\cdot K)}\) sits in the free-to-gentle-forced air band. A turbulent water coefficient three orders of magnitude higher is a different fluid and a different boundary layer, not a “safety factor” on the air number.

## Checkable example

A surface of \(A = 0.20\ \mathrm{m^2}\) at \(80^\circ\mathrm{C}\) faces a well-mixed fluid at \(30^\circ\mathrm{C}\). A correlation or a measurement that actually applies gives \(h = 50\ \mathrm{W/(m^2\cdot K)}\).

- Temperature difference: \(80 - 30 = 50\ \mathrm{K}\). Differences in °C and K match.
- Heat rate: \(\dot{Q} = 50\times 0.20\times 50 = 500\ \mathrm{W}\), from the surface to the fluid, by [eq.heat.convection_newton].
- Flux: \(q'' = 50\times 50 = 2500\ \mathrm{W/m^2}\) by [eq.heat.newton_cooling].
- Reverse the temperatures and the 500 W flows the other way. Double the area, at the same \(h\) and the same temperatures, and the rate doubles.

If that surface is the air-side plate of the earlier example, \(h = 50\) is several times the laminar local value \(7.7\). Something else has to justify 50: turbulence, a fan, or a different geometry. The arithmetic of Newton’s law does not supply that justification.

As a unit check on the Nusselt definition, \(h = 50\), \(L = 0.10\ \mathrm{m}\), and air \(k = 0.026\ \mathrm{W/(m\cdot K)}\) give \(\mathrm{Nu} = 50\times 0.10/0.026 = 192\). That Nu is far above the laminar local result at \(\mathrm{Re}_x = 10^{4}\). The two calculations are consistent only if they describe different flows.

## When a single coefficient fails

- The bulk temperature was taken as an inlet temperature for a long heated tube. The local difference \(T_s - T_b(x)\) shrinks as the fluid heats, and one \(h\) times the inlet difference overstates the duty.
- Properties were evaluated at the wrong temperature. For water being heated, viscosity at the wall can be much lower than viscosity in the bulk. Some pipe correlations carry an explicit viscosity ratio. Dropping that factor outside the correlation’s stated range is less reliable than using a simpler relation inside its range.
- Free and forced flow are the same order (\(\mathrm{Gr}/\mathrm{Re}^{2} \sim 1\)). Use a mixed-convection treatment for that geometry.
- The surface is boiling or condensing and the calculation used a single-phase liquid \(h\). Two-phase coefficients follow a different map; see [Two-phase boiling channel](topic.html?id=two-phase-boiling-channel) when the channel is boiling.
- Radiation is comparable to convection. A room-temperature air film of order \(5\)–\(10\ \mathrm{W/(m^2\cdot K)}\) is the same size as linearized radiation between ordinary surfaces near 300 K. Put radiation in the energy balance beside \(h\), which is the subject of [Thermal radiation basics](topic.html?id=radiation-intro).
- The area in the formula is a projected area, a finned area, or a nominal tube area that does not match the area the correlation used. Fin area needs a fin efficiency before it is multiplied by the local \(h\).
- The solid under the surface has a large Biot number. The surface temperature is then not the center temperature, and a lumped exponential will be early or late.
- Entrance length dominates a short tube. A fully developed Nu underpredicts the average coefficient on a short heated length. Use a developing-flow correlation whose \(L/D\) range you can quote.

## Limits and links

Name the geometry, the regime, the property temperature, and the area basis every time an \(h\) is written down. Correlations that produce Nu for pipes, plates, and the groups above are collected in [Nusselt-number correlations](topic.html?id=nusselt-correlations). Conduction in the wall that the fluid is cooling is [Fourier’s law of conduction](topic.html?id=fourier-conduction). Stacking film, wall, and fouling into one resistance is [Thermal resistance networks](topic.html?id=thermal-resistance). Exchanger duty from terminal temperatures is [Heat exchangers — LMTD](topic.html?id=heat-exchangers-lmtd). The Reynolds-number definition used to choose laminar or turbulent is [Reynolds number](topic.html?id=reynolds-number).
