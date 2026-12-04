---
id: cfd-intro
title: CFD intro
domain: Computational
status: outline
blurb: Discretizing fluid-flow models, choosing closure models, and judging CFD credibility.
tags:
- cfd
- ns
methodologies:
- optimization-simulation
- transport-phenomena
requires:
- computational-engineering-overview
- reynolds-number
equations:
- eq.fluids.reynolds_number_pipe
- eq.comp.cfl
- eq.comp.cfl_condition
- eq.comp.residual_norm
- eq.comp.upwind_idea
- eq.comp.y_plus
- eq.comp.courant_acoustic
- eq.comp.gauss_seidel
- eq.comp.amr_refinement_ratio
citations:
- cite.computational-nasa-cfd-vv
---

# Computational fluid dynamics

Computational fluid dynamics (CFD) turns a continuum description of fluid motion into an approximate numerical solution. A solver does not directly “solve the flow”; it solves a discrete model on a finite mesh, with boundary conditions and numerical choices that must be made explicit. This topic assumes familiarity with [computational engineering](topic.html?id=computational-engineering-overview), conservation laws, and [Reynolds number](topic.html?id=reynolds-number).

## Model choices and discretization

A CFD setup first defines the geometry, fluid properties, operating conditions, and the quantities of interest. The governing model may be compressible or incompressible, steady or time-dependent, and laminar or turbulent. These are modeling assumptions, not switches that make the underlying physics disappear. In turbulent flow, practical computations often use a closure model to represent unresolved turbulent transport; predictions can therefore depend on both the grid and the selected closure.

The mesh divides the flow domain into cells or elements. Finite-volume methods commonly enforce balances over each cell; finite-difference and finite-element approaches provide other ways of approximating derivatives or weak forms. Mesh refinement, near-wall resolution, numerical fluxes, and time-step selection affect accuracy and cost. A converged iterative residual alone does not establish that the predicted engineering quantity is accurate.

## A checkable CFD study

Suppose a team predicts pressure loss through a duct. Before solving, it records inlet flow and thermodynamic conditions, outlet pressure, wall assumptions, geometry, and the chosen pressure-loss quantity. It then repeats the computation on successively finer meshes while holding the physical model and boundary conditions fixed. If the pressure loss changes substantially, the mesh study has exposed unresolved numerical sensitivity; it has not yet identified which physical model is best. The Reynolds-number record `eq.fluids.reynolds_number_pipe` helps organize a regime estimate, but it does not determine turbulence-model adequacy by itself.

## Verification, validation, and limits

Verification asks whether the equations were solved correctly: code checks, conservation checks, iterative convergence, and mesh/time-step studies are examples. Validation asks whether the chosen mathematical model represents the real system well enough for its intended use, using comparison with relevant measurements. NASA’s CFD verification-and-validation overview distinguishes these questions and emphasizes that validation evidence is tied to a particular application (`cite.computational-nasa-cfd-vv`).

Every result is conditional on geometry fidelity, boundary data, properties, numerics, and physical-model assumptions. Report these alongside the output, uncertainty, and observed sensitivity. Validation against one regime does not establish accuracy for a different geometry or operating envelope. Continue to [finite element analysis](topic.html?id=fea-intro) for a related field-discretization method.
