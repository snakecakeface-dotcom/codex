---
id: kirchhoff-laws
title: Kirchhoff’s laws
domain: Electrical
status: outline
blurb: Apply charge conservation at nodes and voltage balance around closed paths
  in lumped circuits.
tags:
- circuits
methodologies:
- circuit-analysis
- conservation-laws
requires:
- ohms-law
- linear-algebra
equations:
- eq.elec.kcl
- eq.elec.kvl
- eq.elec.series_resistors
- eq.elec.parallel_resistors
- eq.elec.ohms_law
- eq.elec.thevenin_voltage
- eq.elec.norton_current
- eq.elec.kvl_impedance
citations:
- cite.electrical-aac-kcl
- cite.electrical-aac-kvl
---

# Kirchhoff’s laws

## Two conservation statements

Kirchhoff's current law (KCL) states that the algebraic sum of currents at a node is zero. This is charge conservation: in the ideal lumped-node model, charge does not accumulate at the junction. The corresponding equation is `eq.elec.kcl`. Kirchhoff's voltage law (KVL) states that signed rises and drops around a closed loop sum to zero; see `eq.elec.kvl`. It follows from energy consistency for lumped circuits when no unmodeled time-varying magnetic flux links the loop.

## A repeatable setup

Choose a reference node and assign each branch a current direction, even if that direction is initially unknown. Write one KCL equation for each independent node and KVL equations for independent loops, then add device laws such as Ohm's law. Negative solved values simply mean the actual direction or polarity is opposite the reference choice. Redundant equations can be discarded; a small network becomes a simultaneous linear system, a natural use of [linear algebra](topic.html?id=linear-algebra).

## Checkable example

At a junction, assume 2 mA and 3 mA enter while an unknown branch current is referenced outward. KCL makes the outward current 5 mA. If instead the unknown were referenced inward, its answer would be -5 mA. For a closed loop with a 9 V rise and two drops, one of which is 4 V, the remaining drop must be 5 V. These checks make sign errors visible before solving larger networks.

## Model boundaries

The laws are applied to the circuit representation, not as isolated component formulas. At high frequency, a loop linked by changing magnetic flux may require an induced-emf term, and a distributed circuit may not admit a single equipotential node. Charge storage at a physical junction is usually negligible in basic lumped analysis but can matter in high-speed structures. Use [series and parallel resistors](topic.html?id=series-parallel-resistors) for simpler networks, and [RC/RL transients](topic.html?id=rc-rl-transients) when stored energy makes voltages and currents time-dependent.

