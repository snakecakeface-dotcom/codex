---
id: capacitors-inductors
title: Capacitors and inductors
domain: Electrical
status: outline
blurb: Ideal capacitors and inductors store energy and relate current to changing
  voltage or voltage to changing current.
tags:
- circuits
- dynamics
methodologies:
- circuit-analysis
- constitutive-relations
requires:
- ohms-law
- derivatives
- integrals
equations:
- eq.elec.capacitor_constitutive
- eq.elec.inductor_constitutive
- eq.elec.energy_capacitor
- eq.elec.energy_inductor
- eq.elec.capacitance_def
citations:
- cite.electrical-aac-capacitor
- cite.electrical-aac-inductor
---

# Capacitors and inductors

## Two kinds of stored energy

A capacitor stores energy in an electric field; its state is associated with the voltage between its plates. An inductor stores energy in a magnetic field; its state is associated with current through its winding. Unlike an ideal resistor, neither element simply dissipates energy: it can return previously stored energy to the surrounding circuit. This distinction explains why their behavior depends on time and why they are central to [RC and RL transients](topic.html?id=rc-rl-transients).

## Constitutive behavior

For a constant ideal capacitance, current entering the positive-voltage terminal is proportional to how quickly capacitor voltage changes; see `eq.elec.capacitor_constitutive`. A constant capacitor voltage therefore means zero ideal capacitor current, while an abrupt voltage change would require an impulse of current in the idealized model. In practice finite source impedance and parasitic effects limit the rate. For an ideal inductor, the terminal voltage follows the rate of change of current, as captured in `eq.elec.inductor_constitutive`. Constant inductor current corresponds to zero ideal terminal voltage; a sudden current jump would require unbounded voltage in the ideal model.

## Checkable example

Suppose a 2 microfarad capacitor voltage rises linearly at 3 volts per millisecond. Its current is 6 milliamperes, directed into the positive-voltage terminal. Units provide a quick check: farads times volts per second gives amperes. If the voltage instead falls at the same rate, the current reverses direction. For an inductor, the corresponding calculation uses inductance times current slope; the polarity depends on the selected passive sign convention.

## Assumptions and limitations

These relations presume ideal lumped elements with fixed values. Real capacitors leak and have equivalent series resistance; real inductors have winding resistance, finite core permeability, and may saturate. At DC steady state, an ideal capacitor is an open circuit and an ideal inductor is a short circuit, but neither simplification describes switching behavior. In AC steady state their frequency-dependent effects lead naturally to [phasors](topic.html?id=ac-phasors) and [impedance](topic.html?id=impedance).
