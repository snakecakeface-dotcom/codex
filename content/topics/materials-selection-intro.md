---
id: materials-selection-intro
title: Materials selection intro
domain: Materials
status: outline
blurb: Ashby charts and multi-objective tradeoffs for design.
tags:
- selection
- design
methodologies:
- constitutive-relations
- optimization-simulation
requires:
- materials-overview
- stress-strain-curves
citations:
- cite.civilmaterials.nist_materials_design
equations:
- eq.materials.safety_factor
- eq.materials.young_modulus
- eq.materials.shear_modulus
- eq.materials.von_mises
- eq.materials.fatigue_basquin
- eq.materials.rule_of_mixtures_e
- eq.materials.conductivity_wiedemann
- eq.materials.diffusivity_arrhenius
- eq.materials.creep_norton
- eq.materials.rule_mixtures_density
- eq.materials.paris_law
---

# Materials selection intro

Materials selection is a constrained design decision, not a search for a universally “best” substance. Translate the function into requirements: loads, temperature, environment, geometry, safety factors, manufacturing route, cost, and service life. Eliminate candidates that cannot satisfy hard constraints before ranking the rest against competing objectives.

Ashby-style property charts display two properties on axes, often with families of materials grouped into regions. A chart can reveal tradeoffs—for example, low density may coincide with lower stiffness—but does not encode every design requirement. The index or performance measure used to compare candidates must follow from the component function and assumptions.

**Example.** For a lightweight tie that must meet a stiffness requirement, first filter out materials whose elastic properties cannot provide the required stiffness at the available geometry. Then compare surviving candidates on density, cost, joining, corrosion, and supply. A chart narrows the search; prototype testing and process assessment resolve the final choice.

## Limits and links

Published property values vary by grade, direction, processing, temperature, and test method. Include uncertainty and realistic manufacturing tolerances; do not treat a chart as a specification. See [Materials engineering overview](topic.html?id=materials-overview) and [Stress–strain curves](topic.html?id=stress-strain-curves).
