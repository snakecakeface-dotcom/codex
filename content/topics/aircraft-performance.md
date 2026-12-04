---
id: aircraft-performance
title: Aircraft performance
domain: Aerospace
status: outline
blurb: Estimating aircraft climb, range, endurance, and takeoff or landing capability
  from forces and energy.
tags:
- aircraft
- performance
- flight
methodologies:
- conservation-laws
- dimensional-analysis
- optimization-simulation
requires:
- aerospace-overview
- flight-mechanics-intro
- aerodynamics-fundamentals
equations:
- eq.aerospace.lift_force
- eq.aerospace.drag_force
- eq.aerospace.rocket_thrust
- eq.mech.newtons_second
- eq.aerospace.thrust_required
- eq.aerospace.endurance_prop
- eq.aerospace.aspect_ratio
- eq.aerospace.induced_drag
- eq.aerospace.ceiling_service
- eq.aerospace.reynolds_aero
- eq.aerospace.oswald_efficiency
- eq.aerospace.prop_efficiency
- eq.aerospace.glide_speed_min_sink
citations:
- cite.aerospace-faa-pilot-handbook
- cite.aerospace-nasa-four-forces
- cite.aerospace-nasa-drag-equation
---

# Aircraft performance

Aircraft performance describes what a particular aircraft can do in a specified configuration and environment: maintain level flight, climb, accelerate, cover distance, or take off and land within available space. The FAA’s handbook treats these as aircraft-performance questions alongside weight and balance (`cite.aerospace-faa-pilot-handbook`). Unlike [flight mechanics](topic.html?id=flight-mechanics-intro), which introduces force balance, this page focuses on how force and energy margins constrain achievable operating outcomes.

## Excess thrust and climb

In a simplified steady climb, thrust available must exceed drag; the excess power, approximately excess thrust times speed, supports the rate of gain of potential energy. Lift and drag scale with the flow condition through [eq.aerospace.lift_force] and [eq.aerospace.drag_force], while engine or propeller capability varies with altitude, speed, and setting. A force balance in level flight is therefore not enough to infer climb performance. The reference area and coefficient definitions used for drag must be consistent with the aerodynamic data.

## Range, endurance, and configuration

Range is distance traveled; endurance is time aloft. They depend on propulsion efficiency or fuel-flow behavior, aircraft mass, speed, altitude, and the chosen operating point. A lower drag condition may improve efficiency, but the best range and best endurance speeds are not generally identical and cannot be read from drag alone. The thrust relation [eq.aerospace.rocket_thrust] is relevant to rocket propulsion and should not be mistaken for a general propeller-aircraft performance model; propulsion type determines the applicable fuel or energy relationship.

## Takeoff, landing, and operational limits

Takeoff and landing distance depend on aircraft mass, lift and drag, thrust or braking, runway slope and surface, wind, pressure altitude, temperature, and pilot technique. Density altitude changes aerodynamic and engine performance; a result from one set of conditions cannot be transferred unchanged to another. Published aircraft flight-manual data and approved procedures govern real operations. This overview is not a dispatch calculation or a substitute for approved performance charts, safety margins, or certification-specific methods. For a turbofan's design-point thrust and fuel-use estimates, see [conceptual turbofan cycle](topic.html?id=turbofan-cycle-design-point).
