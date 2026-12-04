---
id: physiological-fluid-mechanics
title: Physiological fluid mechanics
domain: Biomedical
status: outline
blurb: Use flow and transport models to reason about blood and other physiological
  fluids without overextending idealizations.
tags:
- physiology
- fluid-mechanics
- hemodynamics
methodologies:
- continuum-fields
- conservation-laws
- transport-phenomena
- dimensional-analysis
requires:
- si-units
- algebra-essentials
equations:
- eq.fluids.continuity
- eq.fluids.laminar_friction
- eq.fluids.reynolds_number_pipe
- eq.biomed.poiseuille_flow
- eq.biomed.wall_shear
- eq.biomed.compliance
- eq.biomed.ohm_hemodynamic
- eq.fluids.stokes_drag
- eq.biomed.poiseuille_resistance
- eq.biomed.young_laplace
- eq.biomed.reynolds_vascular
- eq.biomed.fick_principle
- eq.biomed.ejection_fraction
citations:
- cite.biomedical.physiological-flow
---

# Physiological fluid mechanics

Physiological fluid mechanics applies conservation and flow ideas to blood, air, and other fluids moving through biological passages. The continuity relation, [eq.fluids.continuity], connects flow rate and cross-sectional area for a chosen control volume; its simplifications depend on whether density is effectively constant and whether flow is steady. The laminar pipe relation in [eq.fluids.laminar_friction] is useful as an ideal reference for pressure loss, not as a universal law for vessels. Physiological conduits branch, curve, deform, and pulse, while blood is cellular and may exhibit non-Newtonian behavior, especially in small vessels or low-shear conditions.

## Modeling flow in context

The Reynolds number provides a scale comparison for inertial and viscous effects, but a familiar pipe-flow threshold does not define a universal transition in a pulsatile, branching vascular network. Geometry, pulsatility, vessel compliance, entrance effects, and local obstructions can change the flow field. In an engineering model, state the characteristic length, velocity, viscosity, and density used, and clarify whether values are local, averaged, measured, or assumed. Pressure drop, volumetric flow, and wall shear are related outputs of a specified model; none alone fully describes biological function.

A useful workflow is to select a control volume, write mass conservation, characterize the fluid and boundaries, and then choose a constitutive or numerical model appropriate to the scale and question. Higher-fidelity analysis may require coupled fluid-structure interaction or experimentally supported boundary conditions. Measurement itself can perturb flow, and imaging-derived dimensions or flow estimates have uncertainty.

## Limits

These principles explain engineering models, not normal ranges, diagnosis, or individual treatment. Idealized equations cannot establish a clinical conclusion without validated data and appropriate expertise. For the broader discipline context, see [biomedical engineering overview](topic.html?id=biomedical-engineering-overview); for electrical measurement systems, see [biomedical instrumentation](topic.html?id=biomedical-instrumentation).
