---
id: pid-control
title: PID control
domain: Controls
status: outline
path: articles/pid-control.html
blurb: Proportional–integral–derivative loops, tuning intuition, and limits.
tags:
- pid
- feedback
methodologies:
- feedback-control
requires:
- transfer-functions
equations:
- eq.controls.pid_controller
- eq.controls.unity_feedback_closed_loop
- eq.controls.open_loop_l
- eq.controls.pid_parallel
- eq.controls.settling_time_2pct
- eq.controls.overshoot
- eq.mech.damping_ratio
- eq.controls.bandwidth_approx
- eq.controls.ziegler_nichols_ku
- eq.controls.pid_isa
- eq.controls.rise_time_approx
- eq.controls.smith_predictor_idea
- eq.controls.delay_pade_1
concepts:
- concept.feedback_loop
citations:
- cite.wikipedia-pid
- cite.wikipedia-control-theory
sources:
- title: Wikipedia — PID controller
  url: https://en.wikipedia.org/wiki/PID_controller
  note: Survey
- title: NIST — Control systems resources
  url: https://www.nist.gov/
  note: Search industrial control
---

# PID control

PID is a three-term controller: proportional, integral, and derivative. This article answers how the parallel and ISA parameterizations are related, what a second-order closed-loop step is supposed to do under those gains, how the classical ultimate-gain experiment is defined, and which practical effects (saturation, noise, delay) the ideal law leaves out.

The controller sits in a unity-feedback loop. The closed-loop map and the loop transfer are

$$
T(s) = \frac{C(s) G(s)}{1 + C(s) G(s)}
$$

[eq.controls.unity_feedback_closed_loop] and

$$
L(s) = C(s) G(s)
$$

[eq.controls.open_loop_l]. Both records assume a SISO loop with unity sensor path and compatible LTI blocks. \(C(s)\) below is one choice of that controller. Plant modeling is in [Transfer functions](topic.html?id=transfer-functions). Margins of \(L\) are in [Stability and margins](topic.html?id=stability-margins).

## Two ideal forms, one law

The Laplace parallel form is

$$
C(s) = K_{p} + \frac{K_{i}}{s} + K_{d} s
$$

[eq.controls.pid_controller]. \(K_p\) multiplies the error, \(K_i\) has units of one over time, and \(K_d\) has units of time, for a dimensionless error. The record assumes an ideal, unfiltered derivative and the parallel (independent) gain set. Series and ISA gains are related by algebra and are not the same three numbers.

The time-domain statement of that parallel law is

$$
u=K_p e+K_i\int e\,dt+K_d\dot{e}
$$

[eq.controls.pid_parallel]. Same assumptions: ideal continuous PID, no filter, no anti-windup. The derivative of a step in the error is an impulse. On hardware that impulse is a one-sample spike, which is why derivative-on-measurement and a low-pass on the derivative term show up in every serious implementation even though they are outside this record.

The ISA (dependent) form writes the same ideal continuous law with a single gain and two times:

$$
u=K_c\Big(e+\frac{1}{\tau_I}\int e\,dt+\tau_D\dot{e}\Big)
$$

[eq.controls.pid_isa]. Comparing terms with the parallel law gives the translation \(K_p = K_c\), \(K_i = K_c / \tau_I\), and \(K_d = K_c \tau_D\). \(\tau_I\) is the integral time and \(\tau_D\) the derivative time. Vendor screens that ask for “PB, Ti, Td” are in this family; a screen that asks for \(K_p, K_i, K_d\) is parallel. Copying a number from one screen into the other without the translation scales the integral and derivative terms by \(K_c\).

## What each term does to a constant error

- **Proportional.** A constant error \(e\) produces a constant \(K_p e\). With no integral, a plant that needs a nonzero \(u\) to hold a nonzero \(y\) keeps a nonzero offset. Raising \(K_p\) shrinks the offset and eats phase margin.
- **Integral.** A constant error accumulates without bound until the error is zero or the actuator saturates. Integral time \(\tau_I\) is the time the integral term takes to match the proportional term if \(e\) is held constant: the contribution \((K_c / \tau_I) e\, t\) equals \(K_c e\) when \(t = \tau_I\).
- **Derivative.** The term \(K_d \dot{e}\) opposes a rapidly growing error. On a noisy measurement the derivative of the noise dominates \(u\). The ideal \(K_d s\) in [eq.controls.pid_controller] has no pole; a practical filter replaces \(K_d s\) with \(K_d s / (\tau_f s + 1)\). That filter is a design choice, not part of the recorded ideal law.

A PI controller is the same law with \(K_d = 0\). Use it when the measurement is noisy and the plant is already first-order enough that extra lead is unnecessary. A PD controller leaves a constant offset on plants that need a sustained \(u\).

## Second-order numbers used to judge a tuning

Many loops are tuned until the closed-loop step looks like a prototype second-order system. Three records quantify that shape. Percent overshoot is

$$
\%OS=100\exp\!\left(\frac{-\zeta\pi}{\sqrt{1-\zeta^{2}}}\right)
$$

[eq.controls.overshoot], for a prototype second-order step with damping ratio \(\zeta < 1\). The 2% settling time and the 10–90% rise time are

$$
t_s\approx\frac{4}{\zeta\omega_n}
$$

[eq.controls.settling_time_2pct] and

$$
t_r\approx\frac{1.8}{\omega_n}
$$

[eq.controls.rise_time_approx]. Settling assumes a dominant underdamped pair. Rise time assumes an underdamped prototype; the 1.8 factor is a fit to the 10–90% definition, not an exact inverse Laplace result. \(\omega_n\) is in rad/s.

The closed-loop −3 dB bandwidth of that same prototype is

$$
\omega_b\approx\omega_n\sqrt{1-2\zeta^{2}+\sqrt{2-4\zeta^{2}+4\zeta^{4}}}
$$

[eq.controls.bandwidth_approx], for the standard second-order closed-loop form. At \(\zeta = 0.7\) the factor is near 1, so bandwidth and \(\omega_n\) are the same order. At light damping the bandwidth sits above \(\omega_n\) and the overshoot record becomes the binding constraint.

One attached record is a neighbor of this \(\zeta\), not a closed-loop formula. Viscous damping of a mass–spring–damper is

$$
\zeta=\frac{c}{2\sqrt{km}}
$$

[eq.mech.damping_ratio], with \(c\) the viscous coefficient, \(k\) the stiffness, and \(m\) the mass, for a linear damper. It supplies \(\zeta\) only when the plant really is that oscillator. It does not convert PID gains into overshoot. If the plant is that oscillator, compute \(\zeta\) here and then use the overshoot and settling records.

| \(\zeta\) | Overshoot from the formula | Settling scale | Comment |
|---|---|---|---|
| 0.3 | about 37% | \(4/(0.3\omega_n)\) | Light damping; rare as a PID target |
| 0.5 | about 16% | \(4/(0.5\omega_n)\) | Visible overshoot, still common on servos |
| 0.7 | about 4.6% | \(4/(0.7\omega_n)\) | Usual “almost no overshoot” textbook target |
| 1.0 | formula does not apply (\(\zeta < 1\)) | critically damped, separate shape | Overshoot record is underdamped only |

The overshoot column is the prototype formula, not a measurement of a PID loop with a zero. A zero in \(T(s)\) from the derivative term adds overshoot even at the same \(\zeta\).

## Ultimate gain

The classical Ziegler–Nichols experiment defines

$$
K_u=\text{ultimate gain at }P_u
$$

[eq.controls.ziegler_nichols_ku]. \(K_u\) is the proportional gain that produces a sustained oscillation, and \(P_u\) is the period of that oscillation. The record is this definition. It assumes the plant can be taken to the stability boundary safely. Many plants cannot: a heater, a pressure loop, or an unstable mechanical mode is not a candidate for an on-line ultimate-gain test. Use a model or a relay test with a bounded amplitude when the boundary is unsafe.

The classical PID rules attached to that experiment in process-control practice are \(K_c = 0.6 K_u\), \(\tau_I = P_u / 2\), and \(\tau_D = P_u / 8\). Those three numbers are the historical table, not a second catalog equation. They are aggressive. Expect overshoot on the order of the light-damping rows above, and detune \(K_c\) downward when the loop has delay or a sticky actuator.

## Delay

A plant with a pure delay factors as

$$
G_p(s)=G_0(s)e^{-Ts}
$$

[eq.controls.smith_predictor_idea]. \(G_0\) is the delay-free dynamics and \(T\) is the delay. The record is that factorization. A Smith predictor is built by controlling \(G_0\) and subtracting a model of the delayed and undelayed outputs; the predictor algebra itself is not this equation. The factorization fails when the delay varies with operating point (a speed-dependent transport lag) and the model keeps a fixed \(T\).

When a rational controller or a root-locus tool needs a rational plant, the first-order Padé stand-in is

$$
e^{-Ts}\approx\frac{1-Ts/2}{1+Ts/2}
$$

[eq.controls.delay_pade_1]. The assumption is a low-order approximation. Magnitude of the right-hand side is 1 at \(s = j\omega\), matching a pure delay. Phase matches only while \(\omega T\) is modest. Past roughly \(\omega T \sim 1\) the phase error is already several degrees and grows; a higher-order Padé or an explicit delay is then the honest model. The right-half-plane zero at \(s = 2/T\) is an artifact of the approximation and will limit bandwidth if you treat it as physics.

## **Checkable example**

ISA gains \(K_c = 2.4\), \(\tau_I = 1.0\,\mathrm{s}\), \(\tau_D = 0.25\,\mathrm{s}\) match a classical table with \(K_u = 4\) and \(P_u = 2\,\mathrm{s}\) (\(0.6 \times 4 = 2.4\), \(2/2 = 1\), \(2/8 = 0.25\)). Parallel gains from the term-by-term comparison are

\[
K_p = 2.4,\qquad K_i = 2.4 / 1.0 = 2.4\,\mathrm{s}^{-1},\qquad K_d = 2.4 \times 0.25 = 0.60\,\mathrm{s}.
\]

That translation uses [eq.controls.pid_isa] and [eq.controls.pid_controller] under the ideal continuous assumption. It is not a stability proof.

Judge a prototype target \(\zeta = 0.5\), \(\omega_n = 10\,\mathrm{rad/s}\) with the three shape records. Overshoot:

\[
\frac{\zeta\pi}{\sqrt{1-\zeta^2}} = \frac{0.5 \times \pi}{\sqrt{0.75}} \approx 1.814,\qquad \%OS = 100\,e^{-1.814} \approx 16.3\%.
\]

Settling \(t_s \approx 4 / (0.5 \times 10) = 0.80\,\mathrm{s}\). Rise \(t_r \approx 1.8 / 10 = 0.18\,\mathrm{s}\). Bandwidth factor:

\[
1 - 2(0.25) + \sqrt{2 - 1 + 4(0.0625)} = 0.5 + \sqrt{1.25} \approx 1.618,
\]

so \(\omega_b \approx 10 \times \sqrt{1.618} \approx 12.7\,\mathrm{rad/s}\) (about 2.0 Hz). All four numbers assume the prototype second-order step, not a measured PID transient. A derivative zero will add overshoot on top of 16%.

For a mechanical plant that really is a linear damper, \(m = 2\,\mathrm{kg}\), \(k = 50\,\mathrm{N/m}\), \(c = 10\,\mathrm{N\,s/m}\) gives \(\zeta = 10 / (2 \sqrt{100}) = 0.5\) by [eq.mech.damping_ratio]. That \(\zeta\) may be inserted into the overshoot formula. The mass–spring \(\omega_n\) is a different definition and is not one of these PID records; supply \(\omega_n\) from the plant model before using \(t_s\).

A delay check on the Padé record: at \(\omega T = 1\), true delay phase is \(-180/\pi \approx -57.3^\circ\). The Padé phase is \(-2 \arctan(0.5) \approx -53.1^\circ\). Error is about 4° at the edge of the “modest \(\omega T\)” region. Using the approximation inside a margin calculation at that frequency already moves phase margin by those 4°.

## When ideal PID does not apply

- **Saturation and windup.** The integral in the ideal law does not stop when \(u\) is clipped. Clamp the integrator or back-calculate, and test a large step that hits the stop.
- **Derivative noise.** \(K_d s\) on a quantized encoder produces a chatter command. Filter the derivative or differentiate a filtered measurement. State the filter time constant; it adds phase lag.
- **Derivative kick.** A step in \(r\) makes \(\dot{e}\) an impulse. Taking derivative of \(y\) instead of \(e\) removes the kick and changes the closed-loop zeros.
- **Long delay.** If the delay is a large fraction of \(\tau_I\), raising \(K_i\) oscillates. The Smith factorization helps only while \(G_0\) and \(T\) match the plant.
- **Gain that moves.** A nonlinear valve or a mass that changes makes one \((K_p, K_i, K_d)\) local. Schedule or detune for the highest gain in the operating window.
- **Ultimate-gain test.** [eq.controls.ziegler_nichols_ku] assumes the boundary is safe to sit on. If it is not, do not run the experiment.
- **Discrete implementation.** A sample period that is not small next to \(\tau_D\) and next to the plant time constants invalidates the continuous laws. See [Embedded control loops](topic.html?id=embedded-control-loops).

## Limits and links

Ideal parallel and ISA forms omit filtering and anti-windup. Overshoot, settling, rise time, and bandwidth records describe a prototype second-order closed loop. The mechanical damping ratio is the viscous definition of \(\zeta\) for a mass–spring–damper. The ultimate-gain record names \(K_u\) and \(P_u\); it does not contain the classical gain table. The delay record is a factorization, and the Padé record is a low-order rational stand-in.

Loop algebra is in [Transfer functions](topic.html?id=transfer-functions). Margins are in [Stability and margins](topic.html?id=stability-margins). The surrounding loop picture is in [Control systems overview](topic.html?id=control-systems-overview). Sampled PID, PWM, and encoder timing are in [Embedded control loops](topic.html?id=embedded-control-loops).
