---
id: aerospace-overview
title: Aerospace engineering overview
domain: Aerospace
status: outline
blurb: Aerospace design coordinates aerodynamic, propulsion, structural, and flight-control
  disciplines.
tags:
- aerospace
- overview
methodologies:
- continuum-fields
- systems-engineering
requires:
- reynolds-number
- first-law-thermo
equations:
- eq.aerospace.lift_force
- eq.aerospace.rocket_thrust
- eq.aerospace.dynamic_pressure
- eq.aerospace.isp
- eq.aerospace.stall_speed
citations:
- cite.aerospace-nasa-four-forces
- cite.aerospace-nasa-thrust
---

# Aerospace engineering overview

Aerospace engineering brings together aerodynamics, propulsion, structures, flight mechanics, controls, avionics, and mission needs. These are coupled disciplines: changing a wing may alter lift and drag, structural loads, stability, propulsion demand, and mass. The aim is therefore not to optimize one isolated subsystem, but to satisfy mission-level requirements while preserving interfaces, margins, and safety.

## How the disciplines interact

Aerodynamics describes forces and moments created by motion through air. Propulsion creates the forces needed to overcome drag or accelerate a vehicle; its performance depends on flow, thermodynamic state, and the surrounding atmosphere. Structures carry aerodynamic, inertial, and propulsion loads while controlling mass and deformation. Flight mechanics relates these forces and moments to vehicle motion, and control systems use sensors and actuators to regulate that motion.

For a simple fixed-wing aircraft, consider a proposed increase in wing area. It can change lift capability at a given speed, but it also affects structural weight, wetted area, drag, and possibly the placement of control surfaces. The lift-force relation is cataloged as `eq.aerospace.lift_force`, while NASA’s “four forces” overview gives an accessible orientation to lift, weight, thrust, and drag (`cite.aerospace-nasa-four-forces`). The aerodynamic force estimate alone does not answer whether the resulting aircraft meets range, handling, or structural limits.

## A systems view

Begin with mission conditions—payload, range, duration, environment, and operating constraints—and translate them into measurable requirements. Define subsystem boundaries and exchanged quantities such as loads, heat, power, mass flow, and command signals. Iteration is normal: an engine choice changes mass and thermal requirements; a control architecture depends on actuator authority and sensor quality; structural margins constrain allowable maneuvers.

Use models at different fidelity for different decisions. A preliminary sizing model may use simplified steady assumptions; a detailed CFD or finite-element model can investigate local behavior after the design is better defined. Numerical detail does not automatically make a model more trustworthy: each model needs verification, validation evidence, and an operating range.

## Limits and navigation

No single discipline can establish whole-vehicle adequacy. Atmospheric conditions, flight regime, configuration, uncertainty, and certification requirements affect whether a result can be used. A result validated for one configuration or envelope cannot simply be transferred to another. Continue to [aerodynamics fundamentals](topic.html?id=aerodynamics-fundamentals) for lift and drag, [aircraft performance](topic.html?id=aircraft-performance) for operating margins, and [aircraft stability and control](topic.html?id=aircraft-stability-control) for response and control; see [flight mechanics](topic.html?id=flight-mechanics-intro) and [propulsion](topic.html?id=propulsion-intro) for adjacent foundations, then [computational engineering](topic.html?id=computational-engineering-overview) for simulation evidence.

