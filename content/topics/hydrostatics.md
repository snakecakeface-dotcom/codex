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

Hydrostatics describes fluids at rest relative to a container. Pressure is a scalar normal stress; in a static fluid it increases with depth because each lower layer supports the weight above it. For a uniform-density liquid, the pressure difference between elevations is given by [eq.fluids.hydrostatic_pressure]. Absolute pressure includes atmospheric pressure; gauge pressure measures above ambient and should not be confused when comparing with vapor pressure or applying an equation of state.

## Manometers and forces

A manometer uses known fluid-column heights to infer pressure differences. At the same elevation in one connected static fluid, pressure is equal; crossing an interface into a fluid of a different density changes the hydrostatic gradient. Trace from one pressure tap to the other, adding pressure when moving downward and subtracting when moving upward through each column. Use consistent density and elevation units. For a flat submerged surface, pressure varies with depth, so total force is the integral of local pressure over area and acts at the center of pressure, generally below the area centroid.

## Example

For water of density approximately 1000 kg/m³, a tap 3 m below a free surface has about 29.4 kPa gauge pressure under ordinary gravity. The value follows from the hydrostatic pressure relation; it does not depend on the tank's width or plan shape, only fluid density and vertical depth. Add ambient pressure only if absolute pressure is required.

## Assumptions and limits

The simple relation assumes negligible fluid acceleration, constant density, and uniform gravitational acceleration. Layered liquids require piecewise integration; compressible gases may require density to vary with pressure. Surface tension matters in very small capillaries, while flow-induced pressure changes are not hydrostatic. Archimedes' principle follows from integrating pressure over a body's surface: buoyant force equals the weight of displaced fluid. The DOE continuity chapter discusses depth-pressure behavior and Pascal's law. For moving-fluid pressure and head, see [Bernoulli](topic.html?id=bernoulli); for selecting density and viscosity, see [fluid properties](topic.html?id=continuum-and-properties).
