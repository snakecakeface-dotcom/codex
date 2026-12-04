---
id: strength-of-materials
title: Strength of materials
domain: Civil
status: outline
blurb: Stress, strain, axial/bending/torsion, and simple failure criteria.
tags:
- mechanics
- stress
methodologies:
- structural-mechanics
- constitutive-relations
requires:
- statics-structures
- derivatives
citations:
- cite.civilmaterials.openstax_statics
equations:
- eq.civil.axial_stress
- eq.civil.hookes_law_uniaxial
- eq.civil.beam_bending
- eq.civil.shear_stress_avg
- eq.civil.torsion_round
- eq.civil.beam_deflection_simple
- eq.materials.von_mises
- eq.materials.safety_factor
- eq.civil.hooke_axial
- eq.civil.mohr_circle_tau
- eq.civil.section_modulus
- eq.materials.thermal_expansion
- eq.civil.buckling_euler
- eq.materials.creep_norton
- eq.civil.deflection_cantilever
- eq.materials.thermal_stress
- eq.materials.paris_law
---

# Strength of materials

Strength of materials predicts how solid components carry load and deform. Internal forces exposed by a cut are summarized as axial force, shear, bending moment, and torque. Average normal stress is the force intensity over a section; the actual distribution may be nonuniform, especially near holes, supports, or abrupt geometry changes. Strain describes deformation relative to original dimensions, and a material law connects stress and strain only within an applicable regime.

**Checkable example.** A straight uniform bar under a centered axial tensile load has nominal stress proportional to force and inversely proportional to cross-sectional area. Doubling the area at fixed load halves nominal stress; doubling length does not change that stress estimate, but increases elastic extension for the same material and load. These statements assume a small-deformation, uniform bar with centered load and no stress concentrations.

Beams develop bending and shear stresses; shafts develop torsional shear. Real design also checks yielding, fracture, buckling, fatigue, deflection, connections, and load combinations. See [Stress–strain curves](topic.html?id=stress-strain-curves) for measured material response.

## Limits

Idealized mechanics relations require suitable geometry, boundary conditions, and material behavior. They do not replace code design, detailed analysis near discontinuities, or qualified engineering judgment. Safety requires consideration of uncertainty and failure consequences.
