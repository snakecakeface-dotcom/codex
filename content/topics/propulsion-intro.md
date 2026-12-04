---
id: propulsion-intro
title: Propulsion intro
domain: Aerospace
status: outline
blurb: How air-breathing engines and rockets generate thrust through momentum and
  pressure change.
tags:
- propulsion
- nozzle
methodologies:
- thermodynamic-cycles
- conservation-laws
requires:
- aerospace-overview
- ideal-gas
equations:
- eq.aerospace.rocket_thrust
- eq.thermo.ideal_gas
- eq.aerospace.rocket_equation
- eq.aerospace.isp
- eq.aerospace.range_breguet
- eq.aerospace.ceiling_roc
- eq.aerospace.thrust_required
- eq.aerospace.endurance_prop
- eq.aerospace.prop_efficiency
citations:
- cite.aerospace-nasa-thrust
- cite.aerospace-nasa-four-forces
---

# Propulsion

Propulsion produces a net force by exchanging momentum with a working fluid. An aircraft engine typically accelerates surrounding air, while a rocket carries both fuel and oxidizer and expels combustion products. These systems differ in what mass they carry, but both are analyzed by defining a control volume and accounting for momentum flow and pressure at its boundaries.

## Thrust and nozzle behavior

For a rocket, the record `eq.aerospace.rocket_thrust` relates thrust to exhaust momentum flow and the difference between nozzle-exit and ambient pressure. NASA Glenn presents the same control-volume idea and notes that nozzle conditions affect thrust (`cite.aerospace-nasa-thrust`). A nozzle that is ideally expanded has exit pressure close to ambient, so the pressure contribution is small; at other operating pressures it may add to or reduce the momentum contribution. The ideal-gas relation `eq.thermo.ideal_gas` can help describe a gas state, but does not alone specify a real engine’s combustion or nozzle performance.

Air-breathing engines use inlet air and can include compressors, combustors, turbines, and nozzles, depending on architecture. Their usable thrust depends on flight speed, altitude, inlet recovery, component efficiencies, and engine operating limits. A ramjet, turbojet, turbofan, and propeller system are not interchangeable models; each moves and processes air differently.

## Checkable rocket estimate

Suppose a simplified rocket has exhaust mass flow of 20 kg/s and exhaust speed relative to the vehicle of 2,500 m/s. If exit pressure matches ambient, the pressure correction in the keyed relation vanishes, giving a momentum thrust of 50,000 N. This is an idealized estimate rather than a full engine rating: it assumes steady one-dimensional exhaust, ignores transient chamber behavior, and omits vehicle drag and gravity. NASA’s overview of aircraft forces places thrust in relation to drag and weight (`cite.aerospace-nasa-four-forces`).

## Limits and next steps

Specific impulse, propellant consumption, thermal limits, nozzle separation, and installation losses matter for real design. A thrust value at one altitude or throttle setting does not characterize the entire mission. Distinguish engine thrust from net vehicle acceleration, which also depends on mass and other external forces. Continue to [the conceptual turbofan cycle and design point](topic.html?id=turbofan-cycle-design-point) for a first-pass air-breathing engine cycle, [flight mechanics](topic.html?id=flight-mechanics-intro) for aircraft equilibrium, and [aerospace engineering](topic.html?id=aerospace-overview) for the broader subsystem trade space.
