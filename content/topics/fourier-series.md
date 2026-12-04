---
id: fourier-series
title: Fourier series
domain: Mathematics
status: outline
blurb: Represent periodic behavior with harmonics and connect it to boundary-value
  problems.
tags:
- Fourier
methodologies:
- calculus-foundations
requires:
- integrals
- trigonometry
citations:
- cite.topic-fourier-mit
equations:
- eq.math.fourier_coefficient
- eq.math.fourier_series_def
- eq.math.euler_formula
- eq.math.fft_complexity
---

# Fourier series

A Fourier series represents a periodic function as a sum of sinusoidal harmonics. The constant component describes its average level; the first harmonic captures one cycle per period; higher harmonics represent progressively finer variation. This is useful because many engineering systems respond to sinusoidal inputs in a tractable way, and because spatial modes provide building blocks for boundary-value problems.

## Reading the representation

For a chosen period, the sine and cosine terms are orthogonal over a complete cycle. Their coefficients are therefore determined by projecting the target function onto each harmonic using integrals. A function with symmetry can have many coefficients vanish: an even function has no sine terms under a centered interval, while an odd function has no constant or cosine terms. Coefficients depend on the chosen period and interval convention, so always state them before comparing series.

## Checkable example

Consider a periodic square wave that is positive during one half of each cycle and negative during the other half, with the transition points centered symmetrically. Its average is zero and its odd symmetry removes cosine contributions. The remaining sine harmonics alternate in sign and their magnitudes decrease with harmonic number. A useful check is to evaluate a few partial sums away from the jumps: they should approach the plateau values as more modes are included. Near a jump, oscillatory overshoot persists even as the approximation improves; this is not necessarily a coding error.

## Assumptions and limitations

The classical series framework assumes periodicity and suitable integrability; pointwise convergence behavior depends on regularity and on whether the evaluation point is a discontinuity. A finite truncation smooths or rings around sharp features, so it may be poor for peak loads even when the overall approximation is useful. In a PDE solution, basis functions must also satisfy the problem’s boundary conditions. MIT’s PDE course discusses Fourier methods alongside diffusion, wave, and Laplace/Poisson problems. Continue to [PDEs](topic.html?id=pde-intro) and [integrals](topic.html?id=integrals).

The coefficient calculation is sensitive to the interval used to define one period and to the function’s values over that interval. If the measured signal is sampled rather than known continuously, numerical quadrature and finite sampling add separate errors. For practical analysis, inspect the reconstructed signal at sample locations and between them, and do not confuse a visually smooth fit with a physically justified model.

Harmonics also provide a diagnostic view of measured periodic data: a slowly decaying spectrum often signals sharp edges or discontinuities, while a spectrum dominated by a few low modes suggests smoother large-scale behavior. This is a clue, not a unique diagnosis, because noise, sampling, windowing, and instrumentation affect the observed coefficients. Record the sampling interval and preprocessing alongside any computed spectrum.
