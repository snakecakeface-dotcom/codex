---
id: flight-mechanics-intro
title: Flight mechanics intro
domain: Aerospace
status: outline
blurb: Relating aircraft aerodynamic forces and moments to steady and changing flight.
tags:
- flight
- aero
methodologies:
- dimensional-analysis
- conservation-laws
requires:
- aerospace-overview
- bernoulli
- dimensional-analysis
equations:
- eq.aerospace.lift_force
- eq.fluids.reynolds_number_pipe
- eq.aerospace.dynamic_pressure
- eq.aerospace.lift_coefficient
- eq.aerospace.drag_coefficient
- eq.aerospace.load_factor
- eq.aerospace.turn_rate
- eq.aerospace.static_margin
- eq.aerospace.stall_speed
- eq.aerospace.range_breguet
- eq.aerospace.glide_ratio
- eq.aerospace.ceiling_roc
- eq.mech.angular_momentum
- eq.aerospace.lift_curve_slope
- eq.aerospace.induced_drag
- eq.aerospace.thrust_required
- eq.aerospace.glide_speed_min_sink
citations:
- cite.aerospace-nasa-four-forces
---

# Flight mechanics

Flight mechanics studies how aerodynamic and propulsive forces and moments determine an aircraft’s motion. A useful first model treats the aircraft as a rigid body and resolves forces along a chosen set of axes. This lets a learner distinguish a force balance from a statement about how air flows around a wing. The overview of [aerospace engineering](topic.html?id=aerospace-overview) supplies the system context.

## Forces, axes, and assumptions

The familiar four forces are lift, weight, thrust, and drag. Lift is conventionally resolved perpendicular to the freestream, drag opposite it, while thrust and weight directions depend on the vehicle and chosen axes. NASA’s introduction emphasizes these forces and their roles (`cite.aerospace-nasa-four-forces`). In steady, level, straight flight, acceleration is approximately zero, so the net force along each inertial direction is approximately zero. This does not mean each individual force is zero: upward lift balances weight and forward thrust balances drag in the idealized case.

Lift depends on air density, speed, reference area, and an aerodynamic coefficient that changes with configuration and flow condition; the source-of-truth relation is `eq.aerospace.lift_force`. Reynolds number `eq.fluids.reynolds_number_pipe` helps describe the relative importance of inertial and viscous effects, but it cannot by itself determine the lift coefficient. Angle of attack, airfoil shape, compressibility, and separation matter as well.

## Worked scale check

For an illustrative aircraft with density 1.2 kg/m³, speed 50 m/s, reference area 16 m², and lift coefficient 0.5, the keyed lift relation gives 12,000 N of lift. If the aircraft’s weight is about 12,000 N, this is consistent with a steady-level vertical balance under the stated simplified conditions. It is not a prediction of stall speed or a safe operating point: it assumes that the specified coefficient is actually achievable and that unmodeled effects are negligible.

## Beyond steady level flight

When speed, altitude, pitch, or heading changes, force and moment imbalances produce acceleration and rotation. A coordinated turn also changes the direction of lift and requires additional lift to support weight while providing centripetal acceleration. The atmosphere and aircraft configuration set the conditions under which simplified aerodynamic data apply; high angle of attack, transonic effects, icing, or rapidly changing maneuvers require more careful models.

This introduction omits detailed stability derivatives, flexible-body effects, and full six-degree-of-freedom equations. Treat force balances as first-order reasoning, then connect them to [propulsion](topic.html?id=propulsion-intro), control, and measured flight data.
