---
id: criticality-intro
title: Criticality (intro)
domain: Nuclear
status: outline
blurb: Distinguish subcritical, critical, and supercritical multiplication in a fissile
  chain reaction.
tags:
- neutronics
methodologies:
- nuclear-methods
requires:
- neutron-moderation
- fission-basics
equations:
- eq.nuclear.effective_multiplication
- eq.nuclear.reactivity
- eq.nuclear.six_factor
- eq.nuclear.buckling_bare
- eq.nuclear.diffusion_length
- eq.nuclear.one_group_critical
- eq.nuclear.prompt_neutron_lifetime
- eq.nuclear.buckling_cylinder
- eq.nuclear.doppler_coeff_idea
- eq.nuclear.macroscopic_xs
citations:
- cite.nuclear-doe-fission-reactor
- cite.nuclear-nrc-reactor-physics
---

# Criticality (intro)

## A neutron balance idea

Fission can emit neutrons that may cause additional fissions, be absorbed without fission, or escape the system. Criticality describes whether this chain reaction dies away, sustains itself, or grows. The effective multiplication factor, commonly written k-effective, compares neutron populations in successive generations; its generation ratio is recorded as `eq.nuclear.effective_multiplication`. It is below one for a subcritical system, equal to one for a critical steady chain, and above one for a supercritical system. This qualitative interpretation is not a complete design method.

The generation-by-generation picture helps separate criticality from power level. A critical reactor can operate at a stable nonzero power because feedback and control establish a steady population, while an exactly critical configuration can also have a low neutron population. Reactor controls change neutron absorption or leakage; DOE's overview describes control rods as a means to reduce or increase reaction rate. Moderator properties also affect how many neutrons are likely to produce later fissions; see [neutron moderation](topic.html?id=neutron-moderation).

## Distinguish the states

In a subcritical system, the average neutron population decreases across generations. At criticality, it is steady on average. In a supercritical system, it increases, though the time behavior depends on delayed neutrons, feedback, and reactivity insertion. Thus “supercritical” is a neutron multiplication statement, not automatically a claim about an unsafe accident or a particular power excursion.

## Safety and scope

Criticality safety prevents unintended configurations from sustaining a chain reaction through geometry, spacing, moderation, absorption, and inventory controls. Quantitative evaluation requires validated transport or diffusion calculations and evaluated nuclear data; this introductory topic deliberately avoids recipes or numerical safety limits. See [fission basics](topic.html?id=fission-basics) for neutron production and [decay heat](topic.html?id=decay-heat-intro) for heat that remains even after a chain reaction is shut down.

