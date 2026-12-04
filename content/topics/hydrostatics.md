---
id: hydrostatics
title: Hydrostatics
domain: Mechanical
status: outline
blurb: Calculate pressure variation, manometer readings, and buoyant forces in static
  fluids.
tags:
- fluids
- pressure
methodologies:
- transport-phenomena
requires:
- continuum-and-properties
- integrals
equations:
- eq.fluids.hydrostatic_pressure
- eq.fluids.hydrostatic
- eq.fluids.torricelli
- eq.civil.hydrostatic_force_plane
- eq.civil.center_of_pressure
citations:
- cite.mechchem-doe-continuity
---

# Hydrostatics

Hydrostatics answers how pressure varies in a fluid that is not accelerating relative to its container, and how that pressure loads a wall, a gate, or a floating body. The working idea is simple: a lower layer supports the weight of the fluid above it, so pressure rises as you go down. The moment the fluid accelerates — a draining orifice, a spinning bowl, a truck braking with a tank half full — the pressure field gains extra terms and the static formulas become the starting point rather than the answer.

For uniform density and constant gravity the elevation form is

$$
p_2-p_1=\rho g(z_1-z_2)
$$

[eq.fluids.hydrostatic_pressure] assumes a static fluid, density uniform over the elevation interval, and constant gravitational acceleration. \(z\) is positive upward. If point 2 is below point 1, \(z_1 - z_2\) is positive and \(p_2 > p_1\). The depth form writes the same physics with \(h\) as the downward distance:

$$
\Delta p=\rho g h
$$

[eq.fluids.hydrostatic] assumes constant density and an inertialess (static) fluid. Both records are the same model. Use the elevation form when your drawing has survey levels, and the depth form when you have a free-surface sounding.

## Absolute pressure, gauge pressure, and vapor pressure

Gauge pressure is the difference from local atmosphere. Absolute pressure is what an equation of state and a vapor-pressure comparison require. A tap 3 m below a free surface open to the atmosphere reads about 29.4 kPa gauge for water near 1000 kg/m³; the absolute pressure is that value plus about 101 kPa, roughly 130 kPa, if the barometer is near standard sea-level pressure. Vacuum gauges that read “−20 kPa” mean 20 kPa below atmosphere, not 20 kPa absolute.

Cavitation and boiling checks use absolute pressure against vapor pressure. Water’s vapor pressure is near 2.3 kPa at 20 °C and 101 kPa at 100 °C (standard saturation values). A gauge reading of 50 kPa at a hot-water high point can still be below vapor pressure once you reconstruct the absolute value and the local elevation.

## A depth that does not depend on the tank’s width

**Checkable example.** Water with \(\rho = 1000\,\mathrm{kg/m^3}\) and \(g = 9.81\,\mathrm{m/s^2}\), tap 3.00 m below a free surface exposed to atmosphere.

\(\Delta p = 1000 \times 9.81 \times 3.00 = 29.4\,\mathrm{kPa}\) gauge.

The tank can be a 10 mm standpipe or a 50 m reservoir. Horizontal area does not appear in [eq.fluids.hydrostatic]. The free surface must be the surface you think it is: a pressurized blanket gas at 20 kPa gauge adds 20 kPa everywhere below it, and then the 29.4 kPa of liquid adds on top, for 49.4 kPa gauge at the tap.

Sea water is denser. A typical ocean-surface value is about 1025 kg/m³, so 3.00 m gives \(1025 \times 9.81 \times 3 = 30.2\,\mathrm{kPa}\). Brine at 1200 kg/m³ gives 35.3 kPa. Using 1000 kg/m³ on a brine tank is an unconservative wall load.

## Manometers

A manometer is a hydrostatic path between two pressures. At the same elevation inside one connected static liquid, pressure is equal. Crossing into a different fluid changes the gradient \(\rho g\). Walk the path: add \(\rho g \Delta z\) when the path goes down, subtract when it goes up.

Worked two-fluid manometer. Air over a process tap, then 80 mm of water (998 kg/m³) and 40 mm of mercury (use 13 600 kg/m³, a typical room-temperature value) arranged so the mercury column supports the higher pressure. The pressure difference reconstructed along the path is

\(\Delta p = 998 \times 9.81 \times 0.080 + 13600 \times 9.81 \times 0.040 = 0.78\,\mathrm{kPa} + 5.34\,\mathrm{kPa} = 6.12\,\mathrm{kPa}\).

The water leg is real and is often the larger mistake when someone “ignores the light fluid.” On a mercury manometer measuring tens of kilopascals the water leg may be a small correction; on a low-range air-duct manometer it can be the whole signal. Read the sketch. Do not assume every column is mercury.

Inclined manometers multiply the scale length by \(1/\sin\theta\) for a given vertical rise. The hydrostatic \(\Delta p\) still uses the vertical \(h\), not the length along the glass. A 30° incline with 200 mm along the tube is a vertical rise of 100 mm.

## Forces on plane surfaces

Pressure on a submerged wall is not uniform, so the total force is the integral of \(p\,dA\). For a flat surface under a constant-density free-surface liquid, that integral collapses to pressure at the centroid times area:

$$
F=p_c A=\rho g h_c A
$$

[eq.civil.hydrostatic_force_plane] assumes incompressible free-surface hydrostatics. \(h_c\) is the vertical depth of the centroid, not the depth of the top edge and not the slant distance unless the surface is vertical. \(p_c\) here is gauge pressure relative to a free surface at atmospheric pressure; if the free surface is pressurized, add that blanket pressure times \(A\) to the liquid force.

The line of action is the center of pressure, which lies below the centroid for a surface that is not horizontal:

$$
y_{\mathrm{cp}}=y_c+\frac{I_c}{y_c A}
$$

[eq.civil.center_of_pressure] assumes a plane submerged surface. \(y\) is measured in the plane of the surface from the free-surface line (the line where the plane, extended, meets the free surface). \(I_c\) is the second moment of area about a centroidal axis parallel to that free-surface line. The correction \(I_c/(y_c A)\) is always positive for a finite plate, so the center of pressure is deeper than the centroid. On a horizontal floor the pressure is uniform, the correction vanishes in the proper limit, and the force acts through the centroid.

Worked gate. A vertical rectangular gate, width \(b = 2.00\,\mathrm{m}\), height \(h = 1.50\,\mathrm{m}\), top edge 1.00 m below the free surface. Water, \(\rho = 1000\,\mathrm{kg/m^3}\).

Centroid depth: \(h_c = 1.00 + 0.75 = 1.75\,\mathrm{m}\).

Area: \(A = 3.00\,\mathrm{m^2}\).

Force: \(F = 1000 \times 9.81 \times 1.75 \times 3.00 = 51.5\,\mathrm{kN}\).

\(I_c = b h^3/12 = 2.00 \times 1.50^3 / 12 = 0.5625\,\mathrm{m^4}\).

For a vertical gate, \(y_c = h_c = 1.75\,\mathrm{m}\).

\(y_{\mathrm{cp}} = 1.75 + 0.5625/(1.75 \times 3.00) = 1.75 + 0.107 = 1.86\,\mathrm{m}\) below the free surface.

The force acts 0.11 m below the centroid, about 0.36 m above the bottom of the gate. A hinge design that places the resultant at mid-height understates the moment about the top pin. If the same plate is inclined, \(h_c\) stays the vertical depth of the centroid while \(y_c\) becomes the slant distance from the free-surface line; mixing those two lengths is the usual arithmetic error.

## Typical fluid columns

| Fluid | Density used | Column | \(\Delta p\) | Basis |
|---|---|---|---|---|
| Fresh water | 1000 kg/m³ | 1.00 m | 9.81 kPa | Standard engineering round number near 4–20 °C |
| Fresh water | 998 kg/m³ | 10.0 m | 97.9 kPa | Near 20 °C; almost one atmosphere |
| Sea water | 1025 kg/m³ | 10.0 m | 101 kPa | Typical surface salinity, not a deep-ocean profile |
| Mercury | 13 600 kg/m³ | 760 mm | 101 kPa | Typical room-temperature manometer fluid; standard atmosphere is 760 mmHg by definition at 0 °C mercury density |
| Light oil | 850 kg/m³ | 1.00 m | 8.34 kPa | A typical mineral-oil specific gravity near 0.85 |
| Air, 1.20 kg/m³ | 1.20 kg/m³ | 10 m | 118 Pa | Constant-density screen only; real air density also follows the absolute pressure |

Ten metres of water is a useful memory aid: about 98 kPa, close to one bar. Mercury is about 13.6 times denser, so 760 mm of mercury matches that same atmosphere. Air over a 10 m building is a 100 Pa correction, usually inside the uncertainty of a weather-driven barometer, until you are doing a draught or stack calculation where 100 Pa is the whole driving head.

## Layered liquids and piecewise density

A tank with 0.50 m of oil at 850 kg/m³ floating on 2.00 m of water at 998 kg/m³ is not a single \(\rho g h\). From the free surface down to the interface, \(\Delta p = 850 \times 9.81 \times 0.50 = 4.17\,\mathrm{kPa}\). Through the water, add \(998 \times 9.81 \times 2.00 = 19.6\,\mathrm{kPa}\). Pressure at the floor is 23.8 kPa gauge. Using 998 kg/m³ for the whole 2.50 m overstates the load by about 0.6 kPa. The interface is a constant-pressure plane only in the sense that pressure is continuous; the gradient changes abruptly with density.

Slurries and sediments violate the uniform-density assumption inside one “liquid.” A settled layer needs its own density or a numerical integral of \(\rho(z) g\).

## Buoyancy

Archimedes’ result is hydrostatics integrated over a closed surface: the net vertical force equals the weight of the displaced fluid. For an object of volume \(V\) fully submerged in a constant-density liquid, the buoyant force has magnitude \(\rho g V\), upward. A 0.020 m³ steel instrument fully submerged in water at 998 kg/m³ sees an upward force of \(998 \times 9.81 \times 0.020 = 196\,\mathrm{N}\), about 20 kgf, regardless of how heavy the steel is. Whether it floats depends on comparing that force with the object’s weight. A floating body displaces a volume whose weight equals the body’s weight; the submerged volume is then \(m/(\rho)\), not the total geometric volume.

Stability of a floating hull (metacenter above the center of gravity) is a further geometric question. The force magnitude is still Archimedes. This page’s stored equations give the pressure field and the plane-surface resultant, from which the buoyant force can be derived; they do not store a separate metacentric-height formula.

## When the fluid is static in a container that is not an inertial frame

A tank on a truck that accelerates horizontally at \(a\) develops a sloped free surface. The pressure gradient is \(\rho\) times the effective gravity, with components \(g\) downward and \(a\) opposite the acceleration. [eq.fluids.hydrostatic] with a vertical \(h\) measured from a still-water mark is then wrong. The same idea applies to a spinning cylindrical bowl: pressure increases with radius as \(\rho \omega^2 r\), and the free surface is a paraboloid. Those are hydrostatic in the container’s frame only after you change the body force. The stored equations assume ordinary gravity and no container acceleration.

Compressible gas columns over tens of metres can still use a constant density. Over a kilometre of atmosphere, density changes enough that the isothermal or polytropic integral replaces \(\rho g h\). A stack-effect calculation for a building often keeps constant density as a screen and should be revisited if the temperature difference is large and the shaft is tall.

Surface tension matters when the capillary length is comparable to the device. For clean water the capillary rise in a tube is on the order of millimetres once the bore is a few millimetres, and it becomes the whole measurement in a fine manometer or a soil pore. [eq.fluids.hydrostatic] does not include a curvature term \(\sigma(1/R_1+1/R_2)\).

## Torricelli is not a static result

The topic list includes an efflux speed,

$$
V=\sqrt{2 g h}
$$

[eq.fluids.torricelli] assumes an ideal Bernoulli orifice with atmosphere on the free surface and on the jet. It is attached here because tank problems jump from a static depth to a jet, but it is not implied by [eq.fluids.hydrostatic]. Hydrostatics can supply the pressure at a closed orifice, \(\rho g h\). The speed appears only after the fluid moves and Bernoulli (or an energy balance) converts that pressure into \(v^2/2\). For \(h = 2.00\,\mathrm{m}\), the ideal speed is \(\sqrt{2 \times 9.81 \times 2} = 6.26\,\mathrm{m/s}\). Real orifices run slower by a discharge coefficient. Once the jet exists, the tank is no longer strictly static; the formula still treats the free-surface velocity as negligible, which is fair when the tank area is large compared with the hole.

## Moment on the gate, and a wall at a different depth

The 51.5 kN resultant on the worked gate acts at 1.86 m below the free surface. About a hinge at the top edge (1.00 m below the surface) the moment arm is \(1.86 - 1.00 = 0.86\,\mathrm{m}\), so the moment is \(51.5 \times 0.86 = 44\,\mathrm{kN\cdot m}\). About the bottom edge the arm is \(2.50 - 1.86 = 0.64\,\mathrm{m}\) and the moment is 33 kN·m. Quoting 51.5 kN at the centroid (arm 0.75 m from the top edge) gives 39 kN·m and understates the top-hinge moment by about 15%. That gap is exactly \(I_c/(y_c A)\) times the force.

A second depth check for the same water: a seabed instrument at 40 m in fresh water sees \(1000 \times 9.81 \times 40 = 392\,\mathrm{kPa}\) gauge, about 3.9 bar, plus atmosphere if the housing rating is absolute. In sea water at 1025 kg/m³ the gauge value is 402 kPa. Ratings, seals, and penetrators care which fluid and which pressure reference the vendor used. A housing tested to 4 bar gauge has little margin at 40 m of sea water once dynamic wave pressure is added; hydrostatics is the still-water part of that load.

## Horizontal floors and curved surfaces

On a horizontal floor under a free surface, \(h\) is constant, so \(F = \rho g h A\) acts through the centroid. A 2.0 m by 3.0 m sump floor under 1.75 m of water carries \(1000 \times 9.81 \times 1.75 \times 6.0 = 103\,\mathrm{kN}\). The vertical gate in the worked example carried 51.5 kN because its area was 3 m² at a centroid depth of 1.75 m. The floor has twice that area at the same uniform depth, so it carries twice the force. The relation is still [eq.civil.hydrostatic_force_plane]; only the area changed. The center-of-pressure correction is zero on a horizontal surface because pressure does not vary across it.

Curved surfaces (a quarter-circle tainter gate, a tank head) are integrated by components. The horizontal component equals the force on the vertical projection, computed with [eq.civil.hydrostatic_force_plane]. The vertical component equals the weight of fluid above the surface, real or imaginary. Those two components are both hydrostatics; neither is stored as a separate equation here. Resolve them before sizing a pin.

## Field checklist

| Item | What to confirm | Typical error |
|---|---|---|
| Reference | Gauge or absolute, and the barometer if absolute matters | Comparing vapor pressure to a gauge reading |
| Depth | Vertical distance | Measuring along an inclined wall |
| Density | Temperature and fluid, not “water = 1000” by habit | Hot water or brine |
| Free surface | Atmospheric, blanketed, or boiling | Ignoring a nitrogen pad |
| Centroid | Vertical \(h_c\) of the wetted plate | Using the top edge |
| Center of pressure | \(y\) in the plane from the free-surface line | Placing \(F\) at the centroid |
| Layers | One \(\rho g h\) per layer | Averaging densities by feel |
| Motion | Fluid and container actually static | A draining or accelerating tank |

## Failure modes

- Using gauge pressure in a vapor-pressure comparison.
- Measuring \(h\) along a slope instead of vertically in [eq.fluids.hydrostatic].
- Putting the gate force at the centroid. The center of pressure is deeper on a vertical or inclined wall.
- Forgetting a pressurized blanket or a vacuum on the free surface.
- Applying a single density through a stratified tank or a gas column tall enough for \(\rho\) to change.
- Quoting hydrostatics inside a flowing pipe. Wall taps on a moving fluid include velocity-profile and friction effects. A pitot reading is a dynamic measurement; see [Bernoulli equation](topic.html?id=bernoulli).
- Designing a large gate from \(F\) alone and omitting the moment arm \(y_{\mathrm{cp}}\).

Steel and concrete allowable stresses are a structural calculation fed by \(F\) and the center of pressure. Hydrostatics does not know the plate thickness.

## What the 29.4 kPa figure leaves out

The 3 m water result is a still-water gauge pressure for the density you assumed. It does not include:

- wind or wave setup on an open reservoir,
- water-hammer from a valve closure,
- the dynamic pressure \(\rho V^2/2\) if the tap is in a flowing line,
- corrosion allowance or structural load factors,
- a free-surface elevation that is actually 3.2 m because a level transmitter was tared to the wrong nozzle.

Stack those effects in the analysis that owns them. Hydrostatics has finished its job when \(p(z)\) for the static case is stated with density, \(g\), and the pressure reference.

## Limits and links

[eq.fluids.hydrostatic_pressure] and [eq.fluids.hydrostatic] are constant-density, constant-\(g\), static-fluid relations. [eq.civil.hydrostatic_force_plane] and [eq.civil.center_of_pressure] turn that pressure field into a resultant on a plane area. [eq.fluids.torricelli] is an ideal moving-fluid speed that uses the hydrostatic head as an input.

Choose the density from [Continuum hypothesis & fluid properties](topic.html?id=continuum-and-properties). When the fluid moves along a streamline with negligible friction, continue in [Bernoulli equation](topic.html?id=bernoulli). Distributed loads on structural members are picked up in [Statics and structures](topic.html?id=statics-structures) only as far as that page’s scope; the force and the center of pressure computed here are the fluid input.
