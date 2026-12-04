---
id: air-dispersion-intro
title: Air dispersion intro
domain: Environmental
status: outline
blurb: Source emissions, atmospheric transport, and interpreting dispersion-model
  results.
tags:
- air
- dispersion
methodologies:
- transport-phenomena
- continuum-fields
requires:
- environmental-engineering-overview
- fick-diffusion
citations:
- cite.air-dispersion-epa
equations:
- eq.env.gaussian_plume
- eq.env.gaussian_plume_centerline
- eq.env.pasquill_sigma_idea
- eq.env.gaussian_ground_max
- eq.enviro.raoult_henry_partition
- eq.enviro.plumes_rise_idea
---

# Air dispersion: from source to receptor

Air-quality modeling connects a source’s release rate to concentrations at locations where people or ecosystems may be exposed. The chain is source characterization (pollutant, mass emission rate, exhaust conditions, release height and geometry), meteorology (wind, stability, mixing depth), atmospheric transport, and a receptor concentration or deposition estimate. This is a mass-transport problem: wind advects a plume, turbulent motions spread it, and chemical transformation or deposition can remove or alter material. The shared concepts behind this topic are conservation and diffusion; see [Fick diffusion](topic.html?id=fick-diffusion) and the [environmental engineering overview](topic.html?id=environmental-engineering-overview).

## A screening calculation, not a permit result

Imagine a continuous stack release on a steady-wind day. Begin by checking units: an emission rate in grams per second and a modeled concentration in grams per cubic metre must be linked through a dilution volume per time. A higher wind speed generally carries a fixed emission past a receptor faster, while stronger atmospheric mixing spreads it through a larger volume. These are directional checks, not a substitute for a model. A Gaussian plume is a useful idealized way to visualize a steady source and statistically described lateral and vertical spreading; its plume widths encode the assumed turbulence. Do not treat a remembered plume expression as a universal answer: regulatory implementations and source configurations specify their own equations, input processing, and options.

EPA describes dispersion models as mathematical representations used with emissions and meteorological inputs to estimate concentrations at selected downwind receptors. Its model guidance distinguishes preferred/recommended regulatory models, alternatives requiring justification, and screening tools. For a real assessment, identify the applicable program and authority before choosing a model; preserve input provenance, averaging periods, receptor placement, and uncertainty assumptions.

## Limits and checks

Steady-state plume intuition can fail near buildings, in complex terrain, under calm or changing winds, or when chemistry, deposition, or time-varying releases matter. Validate emissions and meteorology, inspect whether the model is approved for the use, and compare predictions with monitoring when appropriate. A plausible number is not evidence of regulatory compliance on its own. Model uncertainty and exposure relevance should be communicated alongside the estimate.

**Related topics:** [Environmental engineering](topic.html?id=environmental-engineering-overview), [Fick diffusion](topic.html?id=fick-diffusion).
