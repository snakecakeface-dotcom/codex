---
id: pde-intro
title: Introduction to PDEs
domain: Mathematics
status: outline
blurb: Understand how spatial and temporal variation leads to heat, wave, and potential
  problems.
tags:
- PDE
methodologies:
- lumped-dynamics
requires:
- ordinary-differential-equations
- multivariable-calculus
- fourier-series
citations:
- cite.topic-pde-mit
equations:
- eq.math.divergence
- eq.chemical.fick_second_law
- eq.math.heat_equation_1d
- eq.math.laplacian
- eq.math.green_identity_2
---

# Introduction to PDEs

A partial differential equation (PDE) relates an unknown field to its changes across two or more independent variables. Unlike an ordinary differential equation, which usually tracks a state along one independent variable such as time, a PDE can describe temperature throughout a solid or pressure throughout a flow domain. The equation alone rarely defines a unique engineering prediction: the domain, initial state, boundary conditions, material properties, and forcing are part of the model.

## Three recurring patterns

Diffusion equations describe smoothing and transport driven by spatial gradients; heat conduction is a familiar example. Wave equations describe propagation with finite-speed oscillatory behavior, as in idealized vibrations. Laplace and Poisson equations describe steady potential fields, with sources absent in the Laplace case and present in the Poisson case. These labels indicate mathematical structure, not a guarantee that a chosen model matches the real system.

## Checkable setup

For one-dimensional transient conduction in a uniform rod, identify position and time as independent variables and temperature as the unknown field. State the rod length, initial temperature profile, and temperatures or heat fluxes prescribed at each end. A separation-of-variables approach seeks spatial modes that obey the boundary conditions and time-dependent amplitudes that obey the evolution law. For a simple fixed-temperature boundary, the spatial modes are sinusoidal; changing the boundary condition changes the admissible modes. Check a candidate solution by substituting it into the PDE and verifying both initial and boundary data, not merely by inspecting a plausible-looking temperature curve.

## Scope and connections

Exact solutions are available only for special geometries, coefficients, and boundary data. Real models may require numerical discretization; mesh resolution, stability, convergence, and conservation then need separate scrutiny. A mathematically solved PDE also inherits all assumptions in the physical model. MIT’s course surveys diffusion, Laplace/Poisson, and wave equations with separation of variables and Fourier methods. Review [ordinary differential equations](topic.html?id=ordinary-differential-equations), [Fourier series](topic.html?id=fourier-series), and [vector calculus](topic.html?id=vector-calculus) before moving to [numerical methods](topic.html?id=numerical-methods).

Classification is useful because it suggests qualitatively different solution behavior and numerical treatment, but real equations can combine mechanisms or have variable coefficients. For a transient problem, a boundary condition describes what happens at the domain edge over time; an initial condition specifies the field at the starting time. Units are a valuable consistency check: every term that is added in a field equation must represent compatible quantities.

The solution method should match the question. Separation of variables is an analytical strategy for suitable linear problems; numerical finite-difference or finite-element methods approximate the field on a discrete representation. Compare a computed result with conservation expectations, a limiting case, or a refined mesh. A visually plausible contour plot alone is weak evidence, especially when boundary conditions strongly shape the field.
