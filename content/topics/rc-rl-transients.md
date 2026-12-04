---
id: rc-rl-transients
title: RC and RL transients
domain: Electrical
status: outline
blurb: Analyze first-order voltage and current responses after switching in resistor-capacitor
  and resistor-inductor circuits.
tags:
- circuits
- ODE
methodologies:
- lumped-dynamics
- circuit-analysis
requires:
- capacitors-inductors
- ordinary-differential-equations
equations:
- eq.elec.capacitor_constitutive
- eq.elec.inductor_constitutive
- eq.elec.first_order_time_constants
- eq.elec.rc_step_voltage
- eq.elec.rl_current
citations:
- cite.electrical-aac-capacitor-transient
- cite.electrical-aac-inductor-transient
---

# RC and RL transients

## What changes at switching?

When a source or switch changes, a circuit with a capacitor or inductor generally cannot jump immediately to its new steady state. A capacitor's voltage and an inductor's current are state variables: finite current cannot produce an instantaneous capacitor-voltage jump, and finite voltage cannot produce an instantaneous inductor-current jump. Their constitutive relations, `eq.elec.capacitor_constitutive` and `eq.elec.inductor_constitutive`, lead to first-order differential equations when combined with resistor laws and [Kirchhoff's laws](topic.html?id=kirchhoff-laws).

## Time constant and response shape

For a single storage element in a linear resistive network, find the resistance seen from the element terminals with independent ideal voltage sources shorted and independent ideal current sources opened. The resulting RC or RL time constant is given by `eq.elec.first_order_time_constants`. A first-order response approaches its final value exponentially: one time constant removes about 63% of the initial-to-final gap. At five time constants, the remaining gap is small (under 1% for the ideal exponential), which is a useful engineering settling estimate rather than an exact universal rule.

## Worked check

A 1 kΩ resistor seen by a 100 μF capacitor gives a 0.1 s time constant. After a step, the capacitor voltage has completed roughly 63% of its total change after 0.1 s; its exact response also depends on initial voltage and final source-driven value. For an RL circuit, calculate resistance in ohms and inductance in henries; their ratio has units of seconds. Check that the initial and final conditions respect continuity of stored-state variables.

## Limits and next steps

The simple time constant applies to a first-order linear circuit with one independent energy-storage state. Coupled storage elements, nonlinear components, saturation, or frequency-dependent parasitics can produce a more complex response. Resistor power is dissipated while stored field energy changes. See [capacitors and inductors](topic.html?id=capacitors-inductors) for device laws and [impedance](topic.html?id=impedance) for sinusoidal steady-state analysis; the latter does not replace transient analysis.

