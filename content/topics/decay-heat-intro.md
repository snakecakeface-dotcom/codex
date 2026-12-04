---
id: decay-heat-intro
title: Decay heat (intro)
domain: Nuclear
status: outline
blurb: Explain why radioactive fission products continue producing heat after reactor
  shutdown and how that heat is managed.
tags:
- safety
- decay
methodologies:
- lumped-dynamics
- nuclear-methods
requires:
- radioactivity-decay
- fission-basics
equations:
- eq.nuclear.exponential_decay
- eq.nuclear.decay_heat_power
- eq.nuclear.activity
- eq.nuclear.half_life
- eq.nuclear.decay_heat_way_wigner_idea
citations:
- cite.nuclear-nrc-decay-heat
- cite.nuclear-nrc-radioactive-decay
---

# Decay heat (intro)

## Shutdown stops fission, not decay

Reactor shutdown suppresses the self-sustaining fission chain reaction, but it does not remove the radioactive fission products already created in fuel. Their subsequent radioactive transformations release energy, some of which appears as heat. The NRC defines decay heat as heat produced by decay of radioactive fission products after a reactor has been shut down. This is why cooling remains important after shutdown and why decay heat is a safety consideration distinct from continued critical operation.

## Why the heat changes with time

Fission creates many radionuclides with different half-lives and decay energies. Their inventories evolve according to radioactive-decay processes; the single-species constant-decay relation is represented by `eq.nuclear.exponential_decay`. A real fuel inventory is a mixture, so total heat depends on each nuclide's amount, decay rate, energy per decay, and the fraction deposited locally. Short-lived products contribute strongly early, while longer-lived products persist. The result is not one universal exponential curve for all times and reactor histories.

## Engineering interpretation

Immediately after shutdown, the fuel still has thermal inertia as well as radioactive heat generation. A cooling system must transfer heat from fuel to the coolant and ultimately to a heat sink, even when reactor power production has ceased. The required response depends on prior operating history, fuel composition, geometry, heat capacity, coolant availability, and time since shutdown. Decay heat is one reason shutdown systems and residual-heat-removal paths remain essential.

## Limits and links

This introduction does not provide a numerical decay-heat correlation or substitute for plant-specific safety analysis. Accurate prediction uses isotope inventories and validated methods with operating history and uncertainty treatment. Review [radioactivity and decay](topic.html?id=radioactivity-decay) for activity and half-life, and [fission basics](topic.html?id=fission-basics) for the origin of fission products. Decay heat describes energy deposited over time, not the same quantity as activity alone.

