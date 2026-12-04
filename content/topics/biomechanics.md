---
id: biomechanics
title: Biomechanics
domain: Biomedical
status: outline
blurb: Apply mechanics to biological structures and movement while accounting for
  geometry, loading, and tissue variability.
tags:
- biomechanics
- mechanics
- tissues
methodologies:
- structural-mechanics
- conservation-laws
- continuum-fields
requires:
- si-units
- algebra-essentials
equations:
- eq.mech.newtons_second
- eq.biomed.hooke_soft_tissue
- eq.biomed.wall_shear
- eq.biomed.young_laplace
- eq.biomed.strain_gauge
- eq.biomed.allometric_idea
citations:
- cite.biomedical.biomechanics-ncbi
---

# Biomechanics

Biomechanics uses mechanics to describe forces, motion, and deformation in biological systems, from whole-body movement to cells and tissues. A model begins by defining the system boundary, coordinate frame, geometry, and loading conditions. For a body segment treated as a rigid object, Newton's second law relates the resultant external force to its mass and acceleration; torques and rotational dynamics are also needed when angular motion matters. In tissue, deformation may require continuum descriptions using stress and strain, with material behavior that can be nonlinear, anisotropic, time-dependent, and spatially variable.

## Modeling a biological structure

A free-body diagram makes external forces and moments explicit: gravity, contact reactions, muscle or tendon forces, and applied loads. The solution depends on assumptions such as rigid links, idealized joints, or a particular distribution of force. These assumptions can make a problem tractable, but they do not reveal internal forces uniquely when the system is statically indeterminate. Measurements, additional constitutive information, or a more detailed model may be required. For deformable structures, boundary conditions and material properties influence the predicted stress field as much as the applied load.

Biological measurements also require care. Motion capture estimates segment kinematics, force platforms measure contact forces, and imaging can provide geometry; none directly measures every internal tissue load. Uncertainty in segmentation, marker placement, timing, or subject-specific properties propagates into estimates. Population-average parameters should not be treated as a personalized model without validation.

## Scope and limits

Biomechanical models support research and engineering design, including prostheses and assistive systems, but a calculated load or movement pattern is not itself a diagnosis or a treatment recommendation. Models are only credible within their validated loading, geometry, and population ranges. See the [biomedical engineering overview](topic.html?id=biomedical-engineering-overview) for lifecycle context and [biomaterials and device materials](topic.html?id=biomaterials-device-materials) for tissue-device interfaces.
