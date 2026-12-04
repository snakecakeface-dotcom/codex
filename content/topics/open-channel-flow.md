---
id: open-channel-flow
title: Open-channel flow intro
domain: Civil
status: outline
blurb: Uniform flow, Froude number, and Manning/Chezy resistance ideas.
tags:
- hydraulics
- water
methodologies:
- transport-phenomena
- dimensional-analysis
requires:
- bernoulli
- reynolds-number
- civil-engineering-overview
equations:
- eq.fluids.bernoulli
- eq.fluids.reynolds_number_pipe
- eq.civil.manning
- eq.fluids.continuity
- eq.fluids.froude_number
- eq.env.weir_discharge
- eq.fluids.hydraulic_diameter
- eq.civil.chezy
- eq.civil.manning_n_range_idea
citations:
- cite.civilmaterials.usgs_open_channel
---

# Open-channel flow intro

An open channel carries liquid with a free surface exposed to a gas, as in a river, canal, or partially full drain. Gravity and bed/bank resistance govern the flow, while the free surface can rise or fall along the reach. Discharge is linked to the cross-sectional mean velocity by continuity; use the existing Bernoulli record only where its idealized assumptions are appropriate, since real channels lose energy to friction.

## Regimes and resistance

The Froude number compares flow inertia with gravity-wave effects. Subcritical flow is relatively tranquil and downstream depth can influence upstream conditions; supercritical flow is rapid and controlled more strongly from upstream. A hydraulic jump can connect the two with substantial energy dissipation. Reynolds number helps describe viscous versus inertial effects but does not by itself classify free-surface behavior.

For steady, approximately uniform flow in a prismatic channel, practitioners often estimate mean velocity with Manning’s empirical resistance relation; it is not universal, and the roughness coefficient reflects channel condition and vegetation. For instance, if a rectangular channel is 4 m wide and flow depth is 1 m, its wetted perimeter is 6 m, area is 4 m², and hydraulic radius is 0.667 m. These geometric inputs are checkable before any resistance estimate is attempted.

## Limits and links

Nonuniform flow, transitions, bends, sediment movement, debris, and changing roughness require more careful analysis. Measurements and site-specific guidance matter for design and flood studies. Continue from [Civil engineering overview](topic.html?id=civil-engineering-overview) and review [Bernoulli equation](topic.html?id=bernoulli).
