---
id: impedance
title: Impedance
domain: Electrical
status: outline
blurb: Use complex impedance to relate voltage and current in sinusoidal steady-state
  circuits.
tags:
- AC
methodologies:
- circuit-analysis
requires:
- ac-phasors
- series-parallel-resistors
equations:
- eq.elec.impedance
- eq.elec.capacitor_constitutive
- eq.elec.inductor_constitutive
- eq.elec.reactance_c
- eq.elec.reactance_l
- eq.elec.resonant_lc
- eq.elec.rlc_impedance
citations:
- cite.electrical-aac-impedance
---

# Impedance

## Beyond resistance

Resistance relates voltage to current without storing energy in the ideal model. In sinusoidal steady state, capacitors and inductors also have voltage-current relationships, but their phase shifts depend on frequency. The phasor Ohm relation `eq.elec.impedance` expresses voltage as the complex impedance times current; impedance's real part represents resistive behavior and its imaginary part represents reactance. It is measured in ohms, but unlike resistance it carries phase information.

## Interpret the components

An ideal resistor's voltage and current are in phase. For a capacitor, the current leads its voltage; for an inductor, current lags. These properties follow from `eq.elec.capacitor_constitutive` and `eq.elec.inductor_constitutive`, translated into the frequency domain. Increasing frequency lowers ideal capacitive reactance magnitude and raises ideal inductive reactance magnitude. These are not resistances that dissipate energy by themselves: ideal reactive elements exchange stored energy with the circuit.

## Example workflow

To solve a single-frequency network, first convert all sources to phasors using one peak-or-RMS convention. Replace each ideal element by its frequency-specific impedance, then apply algebraic forms of Ohm's law and [Kirchhoff's laws](topic.html?id=kirchhoff-laws). For a series network, combine complex impedances and divide the source phasor by the resulting impedance to find current. Recover time-domain sinusoids only after solving, and verify phase signs against the expected lead or lag.

## Limits

Impedance analysis assumes linear sinusoidal steady state at one frequency and idealized lumped elements. If a circuit is switched, has nonlinear devices, or contains significant parasitic/distributed effects, one-frequency impedance alone is insufficient. AC quantities also require consistent RMS versus peak conventions. For the underlying representation, review [AC phasors](topic.html?id=ac-phasors) and the storage-element behavior in [capacitors and inductors](topic.html?id=capacitors-inductors).

