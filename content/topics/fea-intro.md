---
id: fea-intro
title: Finite element analysis intro
domain: Computational
status: outline
blurb: How finite-element models turn field equations into solvable discrete systems.
tags:
- fea
- mesh
methodologies:
- optimization-simulation
- continuum-fields
requires:
- computational-engineering-overview
- linear-algebra
- strength-of-materials
citations:
- cite.computational-mit-fea
- cite.computational-nasa-cfd-vv
equations:
- eq.comp.residual_norm
- eq.civil.beam_bending
- eq.comp.mesh_dof
- eq.math.eigenvalue_problem
- eq.comp.condition_number
- eq.comp.element_stiffness
- eq.comp.jacobi_iteration
- eq.comp.gauss_seidel
- eq.math.svd_rank
- eq.math.green_identity_2
---

# Finite element analysis

Finite element analysis (FEA) approximates a field over a domain by assembling local contributions from a mesh. It is widely used for structural, thermal, and fluid problems, but its output is only as meaningful as the governing model, boundary conditions, and discretization. The broader [computational engineering workflow](topic.html?id=computational-engineering-overview) provides the context for verification and validation.

## From continuum field to algebraic system

In a structural problem, the unknown may be displacement throughout a solid. Rather than requiring the governing differential equations to hold pointwise at every location, a weak formulation balances them in an integral sense against admissible test functions. The domain is partitioned into elements, and within each element the field is approximated using shape functions defined by nodal degrees of freedom. Assembly connects those local element relations into a global sparse system. MIT OpenCourseWare’s finite-element course materials develop these ideas for solids and fluids (`cite.computational-mit-fea`).

Boundary conditions matter as much as the mesh. Essential constraints prescribe a field value, such as a fixed displacement; natural conditions prescribe a force or flux. An incorrect restraint can make the system artificially stiff, singular, or physically unrelated to the hardware. Linear elastic assumptions, small deformation, and isotropic material behavior are convenient but should not be accepted without checking the operating regime.

## Example: a restrained bar

For a straight bar pulled in tension, a one-element model with a constant axial displacement gradient can reproduce the simple uniform response when the material is linear elastic, the section is uniform, and end constraints and load are idealized correctly. Dividing the bar into more elements should not radically change its uniform interior response. A bar with a notch or abrupt geometry change is different: local stress gradients require a more appropriate mesh and careful treatment of stress concentration, and a single coarse element will generally conceal those gradients.

## Verification and limitations

Check mesh refinement for the quantity that supports the decision, not only for a solver residual. Also inspect reaction-force balance, deformation shape, unit consistency, and sensitivity to material or contact assumptions. A converged solution to a discrete model is not proof that either the continuum equations were implemented correctly or that the model represents a physical test. NASA’s CFD V&V overview gives a clear distinction between verification and validation that also applies to field simulation more generally (`cite.computational-nasa-cfd-vv`).

Mesh refinement alone cannot fix a wrong load path, missing joint, inappropriate constitutive law, or unrealistic support. Compare with analytical solutions or experiments where possible, report the applicable regime, and explain how stress singularities or contact effects were handled. See [CFD](topic.html?id=cfd-intro) for another mesh-based field method.

