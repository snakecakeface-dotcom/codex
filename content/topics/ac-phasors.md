---
id: ac-phasors
title: AC phasors
domain: Electrical
status: outline
blurb: Represent single-frequency sinusoids with complex amplitudes so linear AC circuits
  can be solved algebraically.
tags:
- AC
- phasors
methodologies:
- circuit-analysis
requires:
- complex-numbers
- capacitors-inductors
equations:
- eq.elec.capacitor_constitutive
- eq.elec.inductor_constitutive
- eq.math.rms
- eq.elec.reactance_c
- eq.elec.reactance_l
- eq.elec.power_factor
- eq.elec.skin_depth
- eq.elec.rlc_impedance
- eq.elec.decibel_power
- eq.elec.rms_sine
- eq.elec.kvl_impedance
citations:
- cite.electrical-aac-complex-numbers
---

# AC phasors

## Why use a phasor?

A sinusoidal steady-state circuit has voltages and currents that vary in time, but in a linear network driven at one angular frequency, every response has that same frequency. A phasor packages a sinusoid's magnitude and phase into one complex amplitude; differentiation in time then corresponds to multiplication by the frequency factor in the complex representation. This converts differential relations for capacitors and inductors into algebraic ones, making KCL and KVL easier to solve. Phasors describe steady-state behavior, not the switching transient that occurs before the sinusoid settles.

## Conventions and example

Choose one convention before calculating: cosine reference, angular frequency, and either peak or RMS magnitudes. If the source voltage is a cosine with peak amplitude 10 V and phase +30 degrees, its phasor is represented by that amplitude and phase. A resistor current with phasor voltage in phase follows the same phase; a capacitor current leads its voltage by 90 degrees, while an inductor current lags its voltage by 90 degrees. Those phase relationships follow from the capacitor and inductor constitutive equations, recorded as `eq.elec.capacitor_constitutive` and `eq.elec.inductor_constitutive`. Never mix peak and RMS values inside one calculation.

## Check the result

Convert a phasor back to a time sinusoid at the selected frequency and compare its amplitude and phase with the expected circuit behavior. For a purely resistive load the voltage and current phases should match. If a calculated phase shift has the wrong sign, recheck the assumed time convention and the direction of the reference current.

## Limits and next steps

Phasors apply to linear, sinusoidal steady state at a single frequency. A nonlinear element can generate harmonics, and a transient or broadband signal needs a different analysis. The phasor method also assumes ideal lumped components; at sufficiently high frequencies, parasitic and distributed effects matter. Continue to [capacitors and inductors](topic.html?id=capacitors-inductors) for storage-element behavior and [impedance](topic.html?id=impedance) for their frequency-domain model.
