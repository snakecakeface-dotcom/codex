---
id: statics-structures
title: Statics for structures
domain: Civil
status: outline
blurb: Equilibrium of forces and moments on beams, trusses, and frames.
tags:
- statics
- structures
methodologies:
- structural-mechanics
- conservation-laws
requires:
- algebra-essentials
- trigonometry
- civil-engineering-overview
citations:
- cite.civilmaterials.openstax_statics
equations:
- eq.civil.axial_stress
- eq.mech.newtons_second
- eq.civil.beam_deflection_simple
- eq.civil.equilibrium_force
- eq.civil.equilibrium_moment
- eq.civil.beam_bending
- eq.civil.truss_method_joints
- eq.mech.parallel_axis
- eq.civil.section_modulus
- eq.civil.rankine_active
- eq.math.dot_product
- eq.math.cross_product_mag
- eq.mech.virtual_work
- eq.civil.buckling_euler
- eq.civil.mohr_coulomb
- eq.mech.friction_coulomb
- eq.civil.deflection_cantilever
- eq.mech.potential_energy_grav
- eq.civil.center_of_pressure
---

# Statics for structures

Statics studies bodies in equilibrium: translational and rotational acceleration are zero, though loads and internal reactions may be large. Isolate a body with a free-body diagram, show every external force and couple, choose axes, and write independent force and moment balances. The diagram is the model; omitting a support reaction or misrepresenting a distributed load invalidates otherwise correct algebra.

## Worked check

Consider a simply supported 6 m beam carrying a 12 kN point load at its midpoint. With vertical reactions at both ends and no horizontal loading, symmetry gives 6 kN at each support. Check: vertical reactions sum to 12 kN, and moments about the left support balance because the right reaction acts 6 m away while the load acts 3 m away. This result assumes ideal pin/roller supports, a rigid static beam, and no self-weight.

For a truss, cut members and use joint equilibrium; members are idealized as pin-connected two-force elements. For a beam, support reactions are followed by shear-force and bending-moment diagrams. Frames may carry axial force, shear, and moment in a member, so treating every element as a two-force member is inappropriate.

## Limits

Equilibrium determines reactions but does not by itself determine deformation, stress, or whether a structure is safe. Those require material behavior, geometry, load combinations, stability checks, and applicable codes. See [Strength of materials](topic.html?id=strength-of-materials) and [Civil engineering overview](topic.html?id=civil-engineering-overview).
