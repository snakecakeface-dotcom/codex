---
id: stress-strain-curves
title: Stress–strain curves
domain: Materials
status: outline
blurb: Elastic modulus, yield, ultimate strength, and toughness from tests.
tags:
- mechanics
- testing
methodologies:
- constitutive-relations
- structural-mechanics
requires:
- materials-overview
- strength-of-materials
citations:
- cite.civilmaterials.nist_materials_design
equations:
- eq.materials.young_modulus
- eq.civil.hookes_law_uniaxial
- eq.materials.true_stress
- eq.materials.true_strain
- eq.materials.poisson_ratio
- eq.materials.von_mises
- eq.materials.hardness_vickers
---

# Stress–strain curves

A stress–strain curve records a material’s response during a controlled mechanical test. In tension, force and extension are converted to engineering stress and strain using original area and gauge length. The initial approximately linear portion supports an elastic modulus estimate; its slope describes stiffness, not strength.

Beyond the elastic range, many ductile metals deform plastically. Yield strength marks a specified onset criterion for permanent deformation, often using an offset convention when there is no sharp yield point. Ultimate tensile strength is the maximum engineering stress reached; after necking, engineering stress can fall even as local true stress rises. The area under a curve up to fracture relates to energy absorbed per unit volume, but toughness comparisons depend on specimen, rate, temperature, and test protocol.

**Checkable example.** If an initial straight portion rises by 100 MPa over a strain increase of 0.0005, the slope is 200 GPa. Confirm the points lie in the linear elastic region and strain is dimensionless before calling this modulus.

## Limits

Curves depend on test direction, geometry, preparation, temperature, strain rate, and material condition. A small coupon does not guarantee component performance. See [Strength of materials](topic.html?id=strength-of-materials) and [Materials selection intro](topic.html?id=materials-selection-intro).
