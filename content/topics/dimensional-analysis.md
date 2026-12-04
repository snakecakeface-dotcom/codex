---
id: dimensional-analysis
title: Dimensional analysis & Buckingham Π
domain: Mathematics
status: outline
blurb: Build dimensionless groups to check models, correlations, and scale effects.
tags:
- Pi theorem
- similarity
methodologies:
- dimensional-analysis
requires:
- si-units
- algebra-essentials
equations:
- eq.math.buckingham_pi
- eq.fluids.froude_number
- eq.fluids.weber_number
- eq.heat.peclet_number
- eq.chem.schmidt
- eq.chem.damkohler
- eq.chem.sherwood
- eq.fluids.stokes_drag
- eq.fluids.capillary_number
- eq.fluids.weber_breakup_idea
citations:
- cite.topic-dimensional-analysis-nasa
---

# Dimensional analysis & Buckingham Π

Dimensional analysis is a way to expose the structure of a physical problem before selecting a detailed model. A measured quantity has dimensions such as length, mass, time, or temperature; changing from metres to feet changes its numerical value, not its physical dimensions. A valid physical relation must be independent of the arbitrary unit system, so its terms must be dimensionally compatible.

## Building useful groups

The Buckingham Π theorem says that a relation involving *n* dimensional variables and *r* independent base dimensions can be rewritten using the number of independent groups recorded by `eq.math.buckingham_pi`, subject to the theorem’s assumptions. In practice, first list every relevant variable and its dimensions, then form products of powers whose dimensions cancel. Choose repeating variables that span the base dimensions, solve for exponents, and check that each resulting group is dimensionless. The resulting groups are not automatically the correct physics; experiments or governing equations determine the relationship among them.

## Checkable example

For a body moving through a fluid, consider speed, characteristic length, density, and dynamic viscosity. Dimensional reasoning produces a dimensionless ratio comparing inertial and viscous effects. If a model and a geometrically similar test article share that ratio, they are similar with respect to those effects. Before trusting the comparison, check whether compressibility, gravity, or other mechanisms require additional groups. NASA’s tank-pressurization study illustrates the use of dimensional analysis to organize a predictive relation.
## Limits and links

Dimensional analysis detects impossible equations and guides scaling, but it cannot supply an empirical coefficient, prove that a neglected variable is irrelevant, or ensure that a small-scale test reproduces every physical mechanism. Dimensional consistency is necessary, never sufficient, for correctness. Start with [SI units](topic.html?id=si-units), then use [probability and statistics](topic.html?id=probability-statistics) when estimating fitted relationships from noisy measurements.

When selecting variables, include geometry, material properties, operating conditions, and boundary conditions that can plausibly influence the response. Repeating variables should be dimensionally independent and should not include the dependent response. After forming groups, compare the proposed groups with known limiting behavior and measured trends. That final physical check catches errors that dimensional bookkeeping alone cannot identify.
