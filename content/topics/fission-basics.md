---
id: fission-basics
title: Nuclear fission basics
domain: Nuclear
status: outline
blurb: Describe neutron-induced fission, energy release, fission products, and the
  neutron chain reaction.
tags:
- fission
methodologies:
- nuclear-methods
equations:
- eq.nuclear.mass_energy
- eq.nuclear.linear_heat_rate
- eq.nuclear.six_factor
- eq.nuclear.reactivity
citations:
- cite.nuclear-doe-fission-reactor
requires:
- atomic-nucleus
- first-law-thermo
---

# Nuclear fission basics

## Splitting a heavy nucleus

In fission, a heavy nucleus absorbs or interacts with a neutron and splits into two lighter nuclei, called fission products. The event also releases neutrons and energy. The exact product pair is not fixed: many different product combinations are possible, and their distributions depend on the fissile nuclide and incident neutron conditions. The Department of Energy describes fission as a neutron striking a larger atom and initiating its split, with additional neutrons able to start further fissions.

The products and emitted particles have less total rest mass than the initial system. The mass-energy equivalence record `eq.nuclear.mass_energy` expresses the energy associated with the mass difference. In a reactor, much of the released energy becomes kinetic energy of fission products and is transferred to surrounding fuel as heat. The heat then drives a power-conversion cycle; the nucleus itself is not a miniature boiler.

## Chain reaction and control

Some emitted neutrons may cause later fissions, while others are absorbed without fission or escape. When enough neutrons from one generation produce later fissions, events form a chain reaction. The balance among production, absorption, and leakage motivates [criticality](topic.html?id=criticality-intro). Reactor fuel, coolant, moderator, and control elements influence this neutron balance. In many light-water reactors, water both removes heat and slows neutrons, explored in [neutron moderation](topic.html?id=neutron-moderation).

## What this model leaves out

Fission is a nuclear process, distinct from chemical combustion, but not every fission releases useful electricity. Fission products can be radioactive and continue generating [decay heat](topic.html?id=decay-heat-intro) after shutdown. Detailed energy accounting, product yields, neutron spectra, and kinetics require evaluated nuclear data and reactor models. This overview is conceptual and does not specify a fuel design or operating procedure.

