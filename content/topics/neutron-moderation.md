---
id: neutron-moderation
title: Neutron moderation (intro)
domain: Nuclear
status: outline
blurb: Explain how elastic scattering in a moderator reduces neutron energy and changes
  reactor neutron behavior.
tags:
- neutronics
methodologies:
- nuclear-methods
requires:
- fission-basics
citations:
- cite.nuclear-doe-fission-reactor
equations:
- eq.nuclear.mean_free_path
- eq.nuclear.lethargy
- eq.nuclear.six_factor
- eq.nuclear.diffusion_length
- eq.nuclear.migration_area
- eq.nuclear.macroscopic_xs
---

# Neutron moderation (intro)

## Slowing neutrons by scattering

Fission releases neutrons with a range of energies. A moderator is material in which neutrons lose kinetic energy through scattering, especially elastic collisions with nuclei. A neutron can transfer a larger fraction of its energy in a collision with a light nucleus than with a much heavier one; repeated collisions gradually slow it. Ordinary water contains hydrogen, a particularly effective scattering partner, which is why it serves as moderator in light-water reactors. The DOE reactor overview notes that water slows fission neutrons and also acts as coolant in these systems.

Moderation is not the same as neutron absorption. Scattering changes direction and energy; absorption removes a neutron from the population. A moderator is useful when it slows neutrons without absorbing too many, enabling a larger fraction of them to cause later fissions in fuel. The result depends on fuel composition, geometry, moderator amount, temperature, and neutron cross sections, so slowing alone does not guarantee a sustained chain reaction.

## Follow the system effect

Neutron energy influences the probability of interactions with different nuclides. Changing the energy spectrum can therefore change neutron multiplication and reactor response. This is one connection between material choice and [criticality](topic.html?id=criticality-intro). In a reactor, the moderator's temperature and density may also change with operating conditions, coupling thermal-hydraulic behavior to neutronics.

## Limits and links

This qualitative picture does not provide moderation ratios or reactor-specific calculations. Real designs require energy-dependent cross-section data and neutron transport analysis, including leakage and absorption. Some reactors use different moderator materials or are designed to operate with comparatively energetic neutrons. See [fission basics](topic.html?id=fission-basics) for the neutron source and [criticality](topic.html?id=criticality-intro) for how neutron production and losses determine whether a chain reaction grows or declines.

