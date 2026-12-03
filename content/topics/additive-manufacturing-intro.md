---
id: additive-manufacturing-intro
title: Additive manufacturing intro
domain: Manufacturing
status: outline
blurb: Layered processes, design constraints, and common failure modes.
tags:
- additive
- 3d-printing
methodologies:
- manufacturing-process
- constitutive-relations
requires:
- manufacturing-overview
citations:
- cite.civilmaterials.nist_additive_metals
---

# Additive manufacturing intro

Additive manufacturing (AM) builds a part by adding material according to a digital geometry, usually as successive layers. It is not one process: powder-bed fusion, directed-energy deposition, material extrusion, vat photopolymerization, and binder-based processes differ in feedstock, energy source, achievable detail, and post-processing. NIST’s AM metrology work connects process settings to evolving material structure and measured properties, which is why “print it” is not a complete manufacturing specification.

## Design and qualification

Design for AM starts with the function and the production route. Orientation affects supports, stair-stepping, surface finish, and directional properties; enclosed passages or lattice features may be easy to model but difficult to inspect or clean. Designers also account for minimum feature size, build-envelope limits, powder or resin removal, support removal, residual stress, and machining allowances. A qualification plan identifies critical characteristics, inspection methods, and the range of process conditions that produce acceptable parts.

**Checkable example.** A bracket with a horizontal overhang may require supports in a powder-bed process. Reorienting the bracket can reduce supports, but may increase build height and put the critical tensile load across layer interfaces. Compare the two orientations against support-removal access, build time, inspection access, and the loading direction; there is no universal “best” orientation.

## Limits

AM does not automatically reduce cost, waste, or lead time. Feedstock reuse, machine utilization, post-processing, and qualification can dominate. Defects and properties depend on material, machine, parameter set, geometry, and build history, so data from one combination should not be transferred casually to another. Use conventional processes when they better meet cost, throughput, surface, or property requirements. For a broader process map, see [Manufacturing overview](topic.html?id=manufacturing-overview) and [Materials engineering overview](topic.html?id=materials-overview).
