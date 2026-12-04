---
id: vector-calculus
title: Vector calculus
domain: Mathematics
status: outline
blurb: Describe spatial variation, sources, circulation, and flux in vector fields.
tags:
- calculus
- vectors
methodologies:
- calculus-foundations
requires:
- multivariable-calculus
citations:
- cite.topic-vector-calculus-mit
equations:
- eq.math.gradient
- eq.math.divergence
- eq.math.curl
- eq.math.laplacian
- eq.math.green_identity_idea
- eq.math.dot_product
- eq.math.cross_product_mag
- eq.math.line_integral
- eq.math.green_identity_2
---

# Vector calculus

Vector calculus extends differentiation and integration to fields defined over space. A scalar field assigns one value at each location, as with temperature; a vector field assigns a direction and magnitude, as with velocity. The gradient points toward the direction of steepest increase of a scalar field. Divergence measures local net outflow from a small region, while curl measures local tendency to circulate. These operations appear in conservation laws, electromagnetism, fluid mechanics, and heat transfer.

## Local operators and global meaning

Gradient acts on a scalar field and produces a vector field. Divergence acts on a vector field and produces a scalar field; positive divergence indicates a local source-like tendency under the usual orientation. Curl acts on a vector field and produces another vector field whose direction follows the right-hand rule. Line integrals accumulate a field along a path, while surface integrals measure flux through an oriented surface. Orientation and coordinate conventions matter: reversing a curve or surface normal reverses the signed integral.

## Checkable example

Imagine fluid flowing uniformly to the right through a rectangular region. As much fluid enters one side as leaves the other, so the net outward flux is zero and the field has no local source. Now imagine flow spreading radially outward from a point: a small closed surface surrounding that point has positive outward flux. To check a calculated flux, draw the surface normal and ask whether the field points with or against it; a sign inconsistent with the sketch often signals an orientation error.

## Theorems, limits, and navigation

The divergence theorem relates flux across a closed boundary to divergence within its volume; Stokes’ theorem relates circulation around a boundary curve to curl across a spanning surface. They allow an integral over a boundary to be exchanged for an integral over its interior when the field and region satisfy the theorem’s regularity conditions. These are not licenses to ignore singularities, discontinuities, or mismatched orientations. MIT’s multivariable calculus course covers differential, integral, and vector calculus. Continue to [PDEs](topic.html?id=pde-intro), where these operators express field balances, or review [multivariable calculus](topic.html?id=multivariable-calculus).

In Cartesian coordinates, these operators have especially simple component forms, but curvilinear coordinates introduce scale factors and basis-vector changes. Do not transfer a Cartesian formula to cylindrical or spherical coordinates unchanged. A vector field can also have zero divergence or curl locally while global topology, singularities, or boundary conditions still affect integral behavior. Check the domain and smoothness assumptions before applying a theorem.

When interpreting field data, differentiate only after considering spatial resolution and noise: numerical derivatives can amplify measurement fluctuations. Smoothing may help but changes the field and can affect local balances, so report such processing. Integral quantities such as total flux can be more robust than pointwise derivatives, but their accuracy still depends on the surface, sampling, and orientation being modeled correctly.
