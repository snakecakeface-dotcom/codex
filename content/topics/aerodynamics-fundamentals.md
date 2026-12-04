---
id: aerodynamics-fundamentals
title: Aerodynamics fundamentals
domain: Aerospace
status: outline
blurb: How flow conditions and configuration determine aircraft lift, drag, and aerodynamic
  limits.
tags:
- aerodynamics
- flight
- drag
methodologies:
- continuum-fields
- dimensional-analysis
- transport-phenomena
requires:
- aerospace-overview
- compressible-flow-intro
- reynolds-number
equations:
- eq.aerospace.lift_force
- eq.aerospace.drag_force
- eq.fluids.reynolds_number_pipe
- eq.fluids.mach_number
- eq.aerospace.induced_drag
- eq.aerospace.aspect_ratio
- eq.aerospace.thrust_required
- eq.aerospace.reynolds_aero
- eq.aerospace.oswald_efficiency
- eq.fluids.blasius_cf
- eq.fluids.mach_angle
citations:
- cite.aerospace-nasa-four-forces
- cite.aerospace-nasa-drag-equation
- cite.aerospace-faa-pilot-handbook
---

# Aerodynamics fundamentals

Aerodynamics connects an aircraft’s geometry and motion relative to the air to aerodynamic loads. It complements [flight mechanics](topic.html?id=flight-mechanics-intro), which uses those loads to describe motion, and does not itself determine an aircraft’s trajectory or engine performance. Coefficients are compact summaries of complicated flow physics, not universal constants.

## Lift, drag, and coefficient conventions

For a specified reference area and flow state, lift is expressed by [eq.aerospace.lift_force] and drag by [eq.aerospace.drag_force]. Both use dynamic pressure, proportional to density times speed squared. Their coefficients vary with angle of attack, Reynolds number, Mach number, surface condition, and configuration. NASA’s drag discussion emphasizes that drag coefficient includes multiple contributions and that the chosen reference area must be stated (`cite.aerospace-nasa-drag-equation`). An area or coefficient without its convention is incomplete data.

## Flow regime and finite-wing effects

[eq.fluids.reynolds_number_pipe] compares inertial and viscous effects, while [eq.fluids.mach_number] characterizes compressibility through local speed relative to sound speed. These are regime indicators, not formulas for lift or drag coefficients. A finite wing also produces induced drag when it creates lift; increasing aspect ratio can reduce that component but does not eliminate profile, wave, or interference drag. Actual prediction requires relevant test data, validated computational models, or both.

## Stall and model boundaries

As angle of attack increases, lift generally rises over a useful range until flow separation causes a stall; stall is not defined by one universal airspeed. Weight, load factor, density, configuration, and maneuvering all affect the speed at which a given lift demand reaches the available lift limit. Icing, contamination, aeroelastic deformation, high-lift devices, and transonic shocks can invalidate simple coefficient assumptions. The FAA handbook treats flight aerodynamics and operating implications (`cite.aerospace-faa-pilot-handbook`); this page provides fundamentals, not aircraft-specific operating limits.
