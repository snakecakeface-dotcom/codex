---
id: numerical-methods
title: Numerical methods
domain: Mathematics
status: outline
path: articles/numerical-methods.html
blurb: Root finding, quadrature, ODE stepping — what code actually computes.
tags:
- numerics
methodologies:
- numerical-approximation
requires:
- derivatives
- integrals
- linear-algebra
- eigenvalues-eigenvectors
sources:
- title: NIST DLC — Digital Library of Mathematical Functions notes
  url: https://dlmf.nist.gov/
  note: Special functions + refs
- title: Wikipedia — Numerical analysis
  url: https://en.wikipedia.org/wiki/Numerical_analysis
  note: Survey
- title: MIT OCW — 18.330 / computational science materials
  url: https://ocw.mit.edu/search/?q=numerical+methods
  note: OCW search hub
equations:
- eq.math.central_difference
- eq.comp.cfl
- eq.comp.residual_norm
- eq.coding.newton_raphson
- eq.coding.trapezoid_rule
- eq.comp.explicit_euler
- eq.comp.finite_difference_1st
- eq.math.taylor_second
- eq.comp.jacobi_iteration
- eq.comp.gauss_seidel
- eq.comp.richardson_extrap
---

# Numerical methods

Root finding, quadrature, ODE stepping — what code actually computes.

Add `equations:` ids from `knowledge/equations/` as this topic deepens.

Narrative HTML under `web/articles/` remains the current rendered outline; this Markdown file is the structural source for the topic graph and AI index.
