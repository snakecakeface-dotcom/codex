---
id: aircraft-stability-control
title: Aircraft stability and control
domain: Aerospace
status: outline
blurb: How aircraft respond to disturbances and how control inputs change attitude
  and flight path.
tags:
- aircraft
- stability
- control
methodologies:
- feedback-control
- structural-mechanics
- systems-engineering
requires:
- aerospace-overview
- flight-mechanics-intro
- aerodynamics-fundamentals
equations:
- eq.mech.newtons_second
- eq.aerospace.lift_force
- eq.aerospace.static_margin
- eq.aerospace.load_factor
- eq.aerospace.turn_rate
- eq.mech.rigid_euler
- eq.aerospace.lift_curve_slope
- eq.aerospace.dynamic_stability_idea
citations:
- cite.aerospace-faa-pilot-handbook
- cite.aerospace-nasa-four-forces
---

# Aircraft stability and control

Stability concerns the response to a disturbance; control concerns the ability to command and shape motion. A stable aircraft may tend to return toward an equilibrium after a disturbance, while a controllable aircraft has means to change its state. The two properties are related but not interchangeable. This subject extends [flight mechanics](topic.html?id=flight-mechanics-intro) from force balances toward moments, response, and pilot or automatic-control inputs.

## Static tendency and dynamic response

Static stability asks whether the initial aerodynamic moment after a small displacement tends to oppose or reinforce that displacement. Dynamic stability additionally asks how the motion evolves over time: an oscillation may decay, persist, or grow. Longitudinal pitch, lateral roll, and directional yaw responses are coupled in real aircraft. Mass distribution, tail geometry, speed, configuration, and flight condition affect these responses, so a qualitative rule is not a substitute for measured derivatives or a validated model.

## Control surfaces and authority

Elevators primarily command pitch moments, ailerons roll moments, and rudders yaw moments; their effects are coupled through aircraft aerodynamics. Deflection changes local flow and aerodynamic loads, which then alter angular acceleration under [eq.mech.newtons_second]. Control authority depends on dynamic pressure, available deflection, hinge moments, structural limits, and configuration. The FAA handbook introduces flight controls and stability concepts (`cite.aerospace-faa-pilot-handbook`).

## Feedback, handling, and limits

A feedback controller compares measured states with desired states and adjusts control inputs; its performance depends on sensor quality, actuator limits, delay, and the aircraft’s changing dynamics. A control law that works in one envelope may lose margin near stall, at high speed, or with failures. Pilot workload, trim, stability augmentation, and certification requirements affect the practical design. This introduction omits quantitative stability derivatives and does not prescribe aircraft-specific control settings or flight procedures.
