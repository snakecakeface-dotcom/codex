---
id: transfer-functions
title: Transfer functions
domain: Controls
status: outline
path: articles/transfer-functions.html
blurb: Laplace-domain plant models and block-diagram algebra.
tags:
- laplace
- controls
methodologies:
- feedback-control
- lumped-dynamics
requires:
- control-systems-overview
- ordinary-differential-equations
equations:
- eq.controls.first_order_plant
- eq.controls.unity_feedback_closed_loop
- eq.math.laplace_definition
- eq.controls.second_order_wn
- eq.controls.settling_time_2pct
- eq.controls.overshoot
- eq.controls.bandwidth_approx
- eq.controls.sensitivity_fn
- eq.mech.damping_ratio
- eq.controls.complementary_sensitivity
- eq.controls.state_space
- eq.controls.root_locus_angle
- eq.controls.smith_predictor_idea
- eq.controls.sensitivity_peak
- eq.controls.lead_compensator
- eq.controls.lag_compensator
- eq.controls.delay_pade_1
concepts:
- concept.feedback_loop
citations:
- cite.wikipedia-transfer-function
- cite.wikipedia-control-theory
sources:
- title: Wikipedia — Transfer function
  url: https://en.wikipedia.org/wiki/Transfer_function
  note: Survey
- title: LibreTexts — Laplace methods
  url: https://math.libretexts.org/
  note: Search Laplace transform
---

# Transfer functions

A transfer function is the Laplace-domain map from an input to an output under zero initial conditions. This article answers how that map is defined, how series and unity-feedback blocks combine, what the first-order and second-order prototypes predict, and which effects (delay, hidden modes, nonzero initial state) a rational \(G(s)\) leaves out.

The surrounding loop language is in [Control systems overview](topic.html?id=control-systems-overview). Margins of the loop transfer are in [Stability and margins](topic.html?id=stability-margins).

## The transform that defines the function

The unilateral Laplace transform is

$$
F(s)=\int_{0}^{\infty}e^{-st}f(t)\,dt
$$

[eq.math.laplace_definition]. The integral has to converge in some right half-plane. Differentiation in time becomes multiplication by \(s\), once initial conditions are zero or are moved to the input side as extra terms. A transfer function keeps the multiplication and drops the initial-condition terms. That is a modeling choice. A position plant with a nonzero initial velocity is not described by \(G(s)\) alone; the state model below carries \(x(0)\).

Poles are the values of \(s\) where the denominator is zero. Zeros are where the numerator is zero. A pole in the right half-plane grows in time. A zero in the right half-plane does not make the free response grow, but it limits how small the undershoot and the achievable bandwidth can be. Both statements assume a rational function obtained from this transform.

## First-order and second-order prototypes

The standard first-order plant is

$$
G(s) = \frac{K}{\tau s + 1}
$$

[eq.controls.first_order_plant]. \(K\) is the static gain and \(\tau\) is the time constant. Assumptions: LTI lumped model, zero initial conditions. A unit step in the input settles to \(K\), and the output reaches about 63% of that move in one time constant. The pole is at \(s = -1/\tau\).

The prototype second-order system with unit static gain is

$$
G(s)=\frac{\omega_n^{2}}{s^{2}+2\zeta\omega_n s+\omega_n^{2}}
$$

[eq.controls.second_order_wn]. \(\omega_n\) is the undamped natural frequency and \(\zeta\) the damping ratio. The record assumes an LTI second-order model. For \(\zeta < 1\) the poles are \(-\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}\).

Three descriptors of that step response are cataloged. Percent overshoot:

$$
\%OS=100\exp\!\left(\frac{-\zeta\pi}{\sqrt{1-\zeta^{2}}}\right)
$$

[eq.controls.overshoot], prototype underdamped step. Two-percent settling:

$$
t_s\approx\frac{4}{\zeta\omega_n}
$$

[eq.controls.settling_time_2pct], dominant underdamped pair. Closed-loop bandwidth of this same shape:

$$
\omega_b\approx\omega_n\sqrt{1-2\zeta^{2}+\sqrt{2-4\zeta^{2}+4\zeta^{4}}}
$$

[eq.controls.bandwidth_approx], standard second-order form. At \(\zeta = 1\) the overshoot formula does not apply. At \(\zeta > 1\) the system is two real poles and the single-\(\tau\) picture is the better reduction only if one pole dominates.

The mechanical definition

$$
\zeta=\frac{c}{2\sqrt{km}}
$$

[eq.mech.damping_ratio] is a neighbor. It is \(\zeta\) for a linear viscous damper on a mass \(m\) and spring \(k\). Use it when the second-order prototype came from that oscillator. It is not a conversion from a general \(G(s)\) into a damping ratio; for a general quadratic, read \(\zeta\) and \(\omega_n\) off the denominator coefficients.

| Prototype | Static gain | Time scale | Step feature | Assumption that breaks first |
|---|---|---|---|---|
| First order, \(\tau = 2\,\mathrm{s}\), \(K = 1\) | 1 | 63% at 2 s | No overshoot | A second lag near \(\tau\) |
| Second order, \(\zeta = 0.7\), \(\omega_n = 5\,\mathrm{rad/s}\) | 1 | \(t_s \approx 1.1\,\mathrm{s}\) | Overshoot near 5% | An extra zero or a delay |
| Integrator \(1/s\) (not these records) | undefined | grows | ramp | Any friction the ideal integrator omitted |

The integrator row is a reminder that not every plant is one of the two prototypes. Identify the prototype from the denominator you actually have.

## Block algebra and unity feedback

Series blocks multiply. Parallel blocks add. A unity negative-feedback loop around controller \(C\) and plant \(G\) closes to

$$
T(s) = \frac{C(s) G(s)}{1 + C(s) G(s)}
$$

[eq.controls.unity_feedback_closed_loop]. Assumptions: \(H = 1\), SISO, compatible LTI models. If the sensor block is \(H(s)\), the denominator is \(1 + CGH\), which is a different record. Do not use the unity formula for a tachometer inner loop with its own \(H\).

Sensitivity and complementary sensitivity for the unity loop are

$$
S=\frac{1}{1+L}
$$

[eq.controls.sensitivity_fn] and

$$
T=\frac{L}{1+L}
$$

[eq.controls.complementary_sensitivity], with \(L = CG\). They sum to 1. The peak \(M_s = \|S\|_\infty\) [eq.controls.sensitivity_peak] is the worst-case amplification of an output disturbance over frequency. Reading \(S\) and \(T\) from a measured frequency response is legitimate only inside the band where the linear model holds.

Points on the positive-gain root locus satisfy

$$
\angle L(s)=(2k+1)180^{\circ}
$$

[eq.controls.root_locus_angle]. The record is the angle condition. It assumes the positive-gain convention. Magnitude along that locus sets \(K\). A sketch of the locus is a picture of the closed-loop poles of \(T\), not a picture of the open-loop poles, which stay at the poles of \(L\).

## State space next to \(G(s)\)

The LTI state model is

$$
\dot{x}=Ax+Bu,\quad y=Cx+Du
$$

[eq.controls.state_space]. It carries initial conditions and internal modes. The transfer function is the input–output piece of this model after the initial state is set to zero. A mode that is canceled between poles and zeros disappears from \(G(s)\) and can remain in \(A\). If you need that mode — an unstable electrical pole canceled by a sloppy controller zero, a structural mode the sensor cannot see — keep the state model. The record assumes linear time-invariance and does not by itself write the resolvent formula that converts \((A,B,C,D)\) into \(G(s)\).

## Delay, lead, and lag as transfer functions

A delayed plant factors as

$$
G_p(s)=G_0(s)e^{-Ts}
$$

[eq.controls.smith_predictor_idea]. \(e^{-Ts}\) is transcendental, so the product is not rational. The first-order Padé replacement

$$
e^{-Ts}\approx\frac{1-Ts/2}{1+Ts/2}
$$

[eq.controls.delay_pade_1] restores a rational function under a low-order assumption. It adds a right-half-plane zero at \(2/T\). Treat that zero as an approximation artifact when you interpret inverse response.

Lead and lag are rational compensators already in transfer-function form:

$$
C(s)=K\frac{\tau s+1}{\alpha\tau s+1},\quad 0<\alpha<1
$$

[eq.controls.lead_compensator] and

$$
C(s)=K\frac{\tau s+1}{\beta\tau s+1},\quad \beta>1
$$

[eq.controls.lag_compensator]. Lead places the pole above the zero and contributes positive phase between them. Lag places the pole below the zero and reduces low-frequency gain relative to high-frequency gain when \(K\) is chosen to set the high-frequency level, or the reverse reading if \(K\) sets the low-frequency level — fix \(K\) from the static gain you want, \(C(0) = K\). Both assume a SISO linear block.

## **Checkable example**

Plant \(G(s) = 2 / (5s + 1)\), so \(K = 2\) and \(\tau = 5\,\mathrm{s}\) in [eq.controls.first_order_plant]. An input step of size 1 produces a steady output of 2. The output has moved by \(0.63 \times 2 \approx 1.26\) at \(t = 5\,\mathrm{s}\), from the time-constant definition of this prototype.

Close a proportional controller \(C(s) = 1\) in unity feedback. Then \(CG = G\) and

\[
T(s) = \frac{2}{5s + 1 + 2} = \frac{2}{5s + 3} = \frac{2/3}{(5/3)s + 1}.
\]

Steady gain is \(2/3 \approx 0.667\). The closed-loop time constant is \(5/3 \approx 1.67\,\mathrm{s}\). The algebra is [eq.controls.unity_feedback_closed_loop]. Sensitivity at steady state is \(S(0) = 1 / (1 + 2) = 1/3\), and \(T(0) = 2/3\), which sum to 1 as required by the sensitivity records.

Second-order check, separate plant: \(\omega_n = 4\,\mathrm{rad/s}\), \(\zeta = 0.5\). Overshoot factor \(\zeta\pi / \sqrt{1-\zeta^2} \approx 1.814\), so \(\%OS \approx 16.3\%\). Settling \(t_s \approx 4 / (0.5 \times 4) = 2.0\,\mathrm{s}\). These use [eq.controls.overshoot] and [eq.controls.settling_time_2pct] and apply only if this quadratic really is the closed-loop denominator.

Padé check at \(T = 2\,\mathrm{s}\) and \(\omega = 0.5\,\mathrm{rad/s}\): \(\omega T = 1\), true phase \(-57.3^\circ\), Padé phase \(-2\arctan(0.5) \approx -53.1^\circ\). The rational model is already 4° optimistic. That is the content of “low-order approximation” in [eq.controls.delay_pade_1].

If the second-order shape came from \(m\), \(c\), and \(k\), compute \(\zeta\) from [eq.mech.damping_ratio] and only then use the overshoot formula. For a general circuit or thermal quadratic, skip that neighbor and read \(\zeta\) from the denominator.

## When a transfer function is the wrong object

- **Nonzero initial conditions.** The definition used here folds them out. Use [eq.controls.state_space] when \(x(0)\) matters.
- **Nonlinearity.** A transfer function is a linear map. Friction, saturation, and a gain that depends on amplitude need a family of local \(G(s)\) or a different model.
- **Distributed parameters.** A pure delay, a transmission line, and a diffusion PDE are not finite-order rational. Padé and a low-order fit are local in frequency.
- **Hidden cancellation.** An unstable pole canceled by a zero is invisible in \(G(s)\) and present in the hardware.
- **Wrong interconnection.** Unity-feedback \(T\) with an \(H(s)\) that is not 1 is an algebra error, not a modeling subtlety.
- **Identification band.** A \(G(s)\) fitted from 0.1 Hz to 10 Hz does not justify a bandwidth claim at 200 Hz. State the fit band next to the coefficients.
- **Prototype formulas.** Overshoot, settling, and bandwidth records assume their stated second-order shape. A first-order-plus-delay step does not have that overshoot formula.

## Limits and links

Laplace transfer functions in this article use zero initial conditions and a convergent unilateral transform. First-order and second-order records are the two prototypes written above. Unity-feedback algebra assumes \(H = 1\). Sensitivity records assume that same loop. Lead, lag, and Padé records are rational blocks with the assumptions printed on them. The viscous damping ratio is a mechanical neighbor of \(\zeta\). The state-space record is the LTI realization that still has an initial state.

The loop picture is in [Control systems overview](topic.html?id=control-systems-overview). PID coefficients that become \(C(s)\) are in [PID control](topic.html?id=pid-control). Reading margins from \(L(j\omega)\) is in [Stability and margins](topic.html?id=stability-margins). The underlying differential equations are in [Ordinary differential equations](topic.html?id=ordinary-differential-equations).
