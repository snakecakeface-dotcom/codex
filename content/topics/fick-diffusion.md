---
id: fick-diffusion
title: Fick’s laws of diffusion
domain: Chemical
status: outline
blurb: Relate species diffusion flux to concentration gradients and transient spreading.
tags:
- transport
- diffusion
methodologies:
- continuum-fields
- transport-phenomena
requires:
- derivatives
- mass-balances
equations:
- eq.chemical.fick_first_law
- eq.chemical.fick_second_law
- eq.chemical.mass_balance
- eq.chem.sherwood
- eq.chem.schmidt
citations:
- cite.mechchem-nptel-diffusion
---

# Fick’s laws of diffusion

Diffusion is net species transport arising from molecular motion in a concentration gradient. Random molecular motion occurs in all directions; a higher concentration on one side means more molecules move from that side on average, producing net transport down the gradient. For a simple, isothermal binary mixture with constant diffusivity, Fick's first law relates mass diffusive flux to the gradient in species mass fraction: [eq.chemical.fick_first_law]. The negative sign means flux points toward decreasing mass fraction.

The flux is defined relative to a reference velocity, so distinguish diffusive flux from total species flow carried by bulk motion. In a flowing mixture, convection and diffusion can both contribute to species transport. Combining Fick's first law with species conservation gives the transient relation [eq.chemical.fick_second_law] when there is no bulk motion or reaction and density and diffusivity are constant.

## Order-of-magnitude check

Suppose mass fraction falls linearly by 0.10 over 0.01 m, mixture density is 1000 kg/m³, and diffusivity is \(2\times10^{-9}\) m²/s. Applying [eq.chemical.fick_first_law] gives a diffusive flux magnitude \(2\times10^{-5}\) kg/(m²·s). Its direction is from the higher-mass-fraction side toward the lower. This estimate depends on the stipulated constant diffusivity and planar one-dimensional gradient.

## Limitations

Diffusivity depends on species, mixture, temperature, and pressure. In concentrated multicomponent mixtures, a single scalar diffusivity times a concentration gradient may not capture coupled transport; use a model appropriate to composition and reference frame. Diffusion is not the same as effusion through a tiny opening, nor is it a bulk flow rate. NPTEL's species-conservation lecture distinguishes diffusion relative to mixture motion from total species flux; chemical engineering balances then account for accumulation and reaction through [mass balances](topic.html?id=mass-balances). For heat transported by an analogous gradient-driven constitutive law, see [Fourier conduction](topic.html?id=fourier-conduction).

In a mixture, a reported flux must name its reference frame: measured relative to stationary coordinates, it can include bulk advection as well as molecular diffusion. This distinction matters when using experimental concentration profiles to estimate a diffusivity or when coupling a diffusion model to a flowing reactor.
