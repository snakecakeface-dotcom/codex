---
id: sympy-symbolic
title: Symbolic math with SymPy
domain: Coding
status: outline
blurb: Manipulate exact mathematical expressions and verify derivations before numerical
  evaluation.
tags:
- sympy
methodologies:
- computational-workflow
requires:
- python-functions-modules
- derivatives
citations:
- cite.topic-sympy-tutorial
equations:
- eq.math.derivative_limit
- eq.math.chain_rule
- eq.coding.newton_raphson
- eq.math.quadratic_mean_root
- eq.coding.sympy_subs_count
---

# Symbolic math with SymPy

SymPy represents mathematical expressions symbolically rather than immediately replacing every symbol with a floating-point number. It can simplify expressions, differentiate and integrate, solve equations, and manipulate matrices. This is useful for checking algebra, exploring parameter dependence, or deriving a form that can later be evaluated numerically. A symbolic result remains a mathematical object with assumptions and domains, not automatic evidence that a model is physically valid.

## Build expressions deliberately

Create symbols explicitly and state assumptions when they matter, such as a variable being positive or real. Use symbolic equality carefully: in Python, `=` assigns a value, while SymPy expressions describe mathematical relations using its appropriate constructors or equality APIs. Simplification is not a single universal operation; different transformations favor different forms. Ask for the transformation that matches the question, then inspect the result rather than treating a shorter expression as necessarily more correct.

## Checkable example

Let a symbolic displacement be a polynomial in time with unknown coefficients. Differentiate it once to obtain a velocity expression and again to obtain acceleration. Substitute a chosen time and coefficient values only after checking the symbolic derivative, then compare the result with a simple hand calculation. A second check is to integrate the derivative and verify that it recovers the original expression up to a constant. Keep the units of coefficients consistent with the powers of time.

## Limits and navigation

Symbolic solvers may return conditional or incomplete solutions, especially when parameters, singularities, or branch choices matter. Floating-point evaluation introduces numerical error, and a formally simplified expression can be ill-conditioned near special values. Check domains, singular points, and limiting cases; compare with an independent derivation when stakes justify it. The official SymPy tutorial introduces symbolic computation, expressions, calculus, and solvers. For numerical arrays and approximate evaluation, see [NumPy](topic.html?id=numpy-arrays) and [testing numerical code](topic.html?id=testing-numerical-code).

Symbolic and numerical workflows complement one another: derive an expression symbolically, examine whether simplification introduced domain restrictions, and evaluate it numerically over the range of interest. Compare selected evaluations against an independent calculation, especially near singularities or cancellation. If a solver returns several branches, apply initial or boundary conditions and physical constraints before choosing among them.

Symbol naming also affects correctness. SymPy treats separately constructed symbols with the same printed name but different assumptions as distinct objects, so reuse symbol objects or define them consistently. Keep expressions exact as long as possible when rational values or integers are intended; converting to approximate floating-point values early can hide cancellations and make simplification less effective.
