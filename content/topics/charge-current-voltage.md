---
id: charge-current-voltage
title: Charge, current, and voltage
domain: Electrical
status: outline
blurb: Define charge flow, current, potential difference, and consistent reference
  directions in circuits.
tags:
- circuits
methodologies:
- circuit-analysis
- conservation-laws
requires:
- si-units
- algebra-essentials
equations:
- eq.elec.charge_current
- eq.elec.ohms_law
- eq.elec.conductance
- eq.elec.current_density
- eq.elec.rc_step_voltage
citations:
- cite.electrical-aac-basics
- cite.electrical-aac-ohms-law
---

# Charge, current, and voltage

## Three related quantities

Electric charge is measured in coulombs. Current describes charge crossing a chosen surface per unit time; `eq.elec.charge_current` gives the signed instantaneous definition. Conventional current is defined in the direction positive charge would move, so it points opposite electron drift in a metal. The sign of current is not a claim about which microscopic carrier moves; it records the chosen reference direction.

Voltage is a difference in electric potential between two points, measured in volts. In energy terms it is the change in energy per unit charge between those points. A single point has no absolute circuit voltage until a reference node is selected, commonly ground. The passive sign convention is useful: choose voltage polarity across an element and define positive current entering its positive terminal. Then positive power denotes absorbed power, as in [electrical power](topic.html?id=electrical-power).

## Worked check

If 12 coulombs cross a wire cross-section uniformly in 3 seconds, the average current is 4 amperes in the chosen direction. Reversing the reference direction changes the sign to -4 A without changing the physical flow. If a device has 5 V across it, that means each coulomb moving through the potential difference transfers 5 joules of energy; it does not by itself specify current or power.

## From quantities to circuit models

Current and voltage become linked by device laws. For a linear resistor, Ohm's law (`eq.elec.ohms_law`) relates voltage, current, and resistance. A capacitor or inductor has a time-dependent constitutive relation instead. In a network, charge conservation at nodes and energy consistency around loops lead to [Kirchhoff's laws](topic.html?id=kirchhoff-laws); series/parallel reduction is one way to apply them efficiently.

## Boundaries

The elementary lumped-circuit model assumes each component can be assigned a well-defined terminal voltage and current. At high frequencies or with long conductors, propagation and field effects may require distributed electromagnetic models. Always attach units and polarity/reference directions to measured values; a numerical answer without these conventions can be ambiguous.

