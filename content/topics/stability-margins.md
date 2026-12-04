---
id: stability-margins
title: Stability and margins
domain: Controls
status: outline
path: articles/stability-margins.html
blurb: BIBO stability intuition, gain/phase margins, and Nyquist ideas.
tags:
- stability
- frequency-domain
methodologies:
- feedback-control
- linear-algebra-methods
requires:
- transfer-functions
- complex-numbers
equations:
- eq.controls.gain_margin
- eq.controls.open_loop_l
- eq.controls.phase_margin
- eq.controls.settling_time_2pct
- eq.controls.sensitivity_fn
- eq.controls.bandwidth_approx
- eq.controls.complementary_sensitivity
- eq.elec.decibel_power
- eq.controls.lyapunov_idea
- eq.controls.root_locus_angle
- eq.controls.gain_margin_db
- eq.controls.nyquist_encirclements
- eq.controls.rise_time_approx
- eq.controls.sensitivity_peak
- eq.controls.lead_compensator
- eq.controls.lag_compensator
- eq.controls.bandwidth_crossover
concepts:
- concept.feedback_loop
citations:
- cite.wikipedia-gain-margin
- cite.wikipedia-control-theory
sources:
- title: Wikipedia — Gain margin
  url: https://en.wikipedia.org/wiki/Gain_margin
  note: Survey
- title: Wikipedia — Nyquist stability criterion
  url: https://en.wikipedia.org/wiki/Nyquist_stability_criterion
  note: Criterion
---

# Stability and margins

Stability asks whether a bounded command, disturbance, or initial condition produces a bounded response. Margins ask how much gain or phase you can add before that stops being true. This article answers how gain margin and phase margin are read from the loop transfer, how they relate to the sensitivity function, what the Nyquist count is doing, and where a single margin number misleads.

The loop transfer under unity feedback is

$$
L(s) = C(s) G(s)
$$

[eq.controls.open_loop_l]. Margins, sensitivity, and crossover below are properties of this \(L\). The record assumes a SISO cascade and a unity sensor path. Plant construction is in [Transfer functions](topic.html?id=transfer-functions). The controller that often builds \(C(s)\) is in [PID control](topic.html?id=pid-control).

## BIBO and the closed-loop poles

BIBO stability for a proper rational closed-loop map means every pole lies in the open left half-plane, with no unstable pole-zero cancellation hiding a growing mode. A constant-amplitude oscillation is the boundary, not the interior. Time-domain cousins of that statement, for a dominant underdamped pair only, are

$$
t_s\approx\frac{4}{\zeta\omega_n}
$$

[eq.controls.settling_time_2pct] and

$$
t_r\approx\frac{1.8}{\omega_n}
$$

[eq.controls.rise_time_approx]. They measure speed once the loop is already stable and second-order. They are not margin definitions. A loop can settle in 0.5 s in the linear model and still have a phase margin of a few degrees, so the settling time looks fine until a small extra delay appears.

The −3 dB bandwidth of the second-order prototype,

$$
\omega_b\approx\omega_n\sqrt{1-2\zeta^{2}+\sqrt{2-4\zeta^{2}+4\zeta^{4}}}
$$

[eq.controls.bandwidth_approx], is likewise a closed-loop speed number. Gain crossover, defined later, is a different frequency.

## Gain margin and phase margin

Phase crossover \(\omega_{\mathrm{pc}}\) is where \(\angle L(j\omega) = -180^\circ\). Gain margin is the reciprocal of the magnitude there:

$$
\mathrm{GM} = \frac{1}{\lvert L(j\omega_{\mathrm{pc}})\rvert}
$$

[eq.controls.gain_margin]. The record assumes a standard SISO reading and a uniquely defined phase crossover for the loop of interest. In decibels the same quantity is

$$
\mathrm{GM}_{\mathrm{dB}}=20\log_{10}\frac{1}{|L(j\omega_{\mathrm{pc}})|}
$$

[eq.controls.gain_margin_db], again for a SISO frequency-response definition. \(\mathrm{GM} > 1\) (positive decibels) means the magnitude at phase crossover is below 1, so the Nyquist plot has not yet reached the critical point by gain alone.

Gain crossover \(\omega_{\mathrm{gc}}\) (also written \(\omega_c\)) is where the magnitude is unity:

$$
\omega_c:\ |L(j\omega_c)|=1
$$

[eq.controls.bandwidth_crossover]. Phase margin is the angle still remaining above \(-180^\circ\) at that frequency:

$$
\mathrm{PM}=\angle L(j\omega_{\mathrm{gc}})+180^{\circ}
$$

[eq.controls.phase_margin]. Assumptions: unity-feedback SISO, and a defined gain crossover. A positive phase margin means \(L(j\omega_c)\) lies short of the negative real axis.

| Reading | Typical design band | What it is protecting | Basis |
|---|---|---|---|
| Gain margin | about 6–12 dB (\(\mathrm{GM}\) about 2–4) | Extra gain from a model error or a retune | Industrial loop-shaping practice for SISO servos and process loops |
| Phase margin | about 30–60° | Extra delay or extra poles near crossover | Same practice; 30° is already oscillatory |
| \(M_s\) | often held below about 1.4–2 | Peak disturbance sensitivity | Frequency-domain robustness targets; see below |

These bands are targets used when a single crossover exists. They are not theorems. A conditionally stable loop can show a healthy classical margin in one gain range and be unstable in another.

One attached decibel definition is a neighbor, not the margin. Power level in decibels is

$$
G_{\mathrm{dB}}=10\log_{10}\frac{P}{P_0}
$$

[eq.elec.decibel_power], for positive power \(P\) and reference \(P_0\). The factor is 10 because the argument is a power ratio. Loop-gain margins use the factor 20 because \(|L|\) is an amplitude ratio. Do not convert a power measurement with the gain-margin formula or the reverse.

## Sensitivity

With unity feedback the sensitivity and complementary sensitivity are

$$
S=\frac{1}{1+L}
$$

[eq.controls.sensitivity_fn] and

$$
T=\frac{L}{1+L}
$$

[eq.controls.complementary_sensitivity]. Both assume unity-feedback SISO. Adding the two expressions gives \(S + T = 1\) at each \(s\), which is the content of the complementary-sensitivity record’s statement that \(T + S = 1\). \(S\) maps a load disturbance at the output into the output. \(T\) maps the reference (and sensor noise) into the output. Where \(|L|\) is large, \(|S|\) is small and \(|T|\) is near 1. Where \(|L|\) is small, \(|S|\) is near 1 and the loop is doing nothing.

The peak of \(|S|\) on the imaginary axis is

$$
M_s=\|S\|_{\infty}
$$

[eq.controls.sensitivity_peak], the SISO \(H_\infty\) peak. \(M_s = 1\) would be perfect, and it is not available over all frequencies because \(S\) must return to 1 past the loop bandwidth. A peak near 2 means some frequency is amplified by about 6 dB in the disturbance path. Large \(M_s\) and small phase margin travel together; the peak is the better single number when more than one crossover exists, because it does not depend on picking “the” \(\omega_c\).

## Nyquist count and root-locus angle

Margins are local. The global count is

$$
Z=N+P
$$

[eq.controls.nyquist_encirclements]. \(P\) is the number of open-loop right-half-plane poles, \(N\) is the encirclement count of the critical point on the standard contour (clockwise in the convention that makes this formula hold), and \(Z\) is the number of closed-loop right-half-plane poles. Closed-loop stability is \(Z = 0\). If \(P = 0\), that is \(N = 0\). A loop with \(P = 1\) must encircle in the stabilizing direction; “no encirclement” is then unstable. Gain margin does not encode \(P\).

On the root locus, points \(s\) that can be closed-loop poles for some positive gain satisfy the angle condition

$$
\angle L(s)=(2k+1)180^{\circ}
$$

[eq.controls.root_locus_angle], for integer \(k\), under the positive-gain convention. The magnitude condition sets the gain. The angle condition is why loci leave a complex pole perpendicular to the real axis only for specific geometry, and why a real-axis segment is on the locus when the number of real poles and zeros to its right is odd. The record is the angle test, not a plotting procedure.

A state-space neighbor of these frequency tests is the quadratic candidate

$$
V(x)=x^{T}Px,\quad P=P^{T}>0
$$

[eq.controls.lyapunov_idea]. It is a positive-definite function of the state, not a Bode margin. Stability still requires \(\dot{V} < 0\) along the closed-loop vector field. Use it when the design is already in state space. Do not convert \(V\) into a phase margin; the records do not supply that map.

## Lead and lag as margin tools

A phase-lead compensator is

$$
C(s)=K\frac{\tau s+1}{\alpha\tau s+1},\quad 0<\alpha<1
$$

[eq.controls.lead_compensator]. The zero sits at \(-1/\tau\) and the pole at \(-1/(\alpha\tau)\), which is higher in frequency because \(\alpha < 1\). Between them the phase of \(C\) is positive, so a lead network is the usual tool for buying phase margin near crossover. The price is a rising magnitude through that band, which moves gain crossover higher.

A phase-lag compensator is

$$
C(s)=K\frac{\tau s+1}{\beta\tau s+1},\quad \beta>1
$$

[eq.controls.lag_compensator]. The pole is at a lower frequency than the zero. Below the zero, lag reduces gain. Used well below crossover, it improves low-frequency gain (and therefore steady error) while leaving phase margin almost alone. Used near crossover, the negative phase eats the margin the lag was not supposed to touch.

Both records assume a SISO linear compensator. They are not PID. A PID derivative term is a lead-like action with an ideal zero and no finite pole; the lead record is the version with a pole that stops the high-frequency gain from rising forever.

## **Checkable example**

Suppose at phase crossover \(|L(j\omega_{\mathrm{pc}})| = 0.25\). Then

\[
\mathrm{GM} = 1/0.25 = 4, \qquad \mathrm{GM}_{\mathrm{dB}} = 20\log_{10}(4) \approx 12.0\,\mathrm{dB}.
\]

The two lines are [eq.controls.gain_margin] and [eq.controls.gain_margin_db]. A gain increase by a factor of 4, or about 12 dB, puts the loop on the critical point if this is the only phase crossover and \(P\) is unchanged.

Suppose at gain crossover the angle is \(-135^\circ\). Then

\[
\mathrm{PM} = -135^\circ + 180^\circ = 45^\circ
\]

by [eq.controls.phase_margin]. Both numbers sit in the “typical design band” table. They still do not report \(M_s\).

A delay of \(\Delta t = 2\,\mathrm{ms}\) at a crossover of \(\omega_c = 300\,\mathrm{rad/s}\) (about 48 Hz) removes \(\omega_c \Delta t = 0.60\,\mathrm{rad} \approx 34^\circ\) of phase. The 45° margin falls to about 11°. Settling-time optimism is the failure mode: the linear undelayed model never saw those 34°.

For comparison, a power ratio of 4 is \(10\log_{10}(4) \approx 6.0\,\mathrm{dB}\) by [eq.elec.decibel_power], half the amplitude-margin number. The factor-of-two difference is the 10-versus-20 definition, not a second stability result.

Prototype speed at the same damping used in the PID article, \(\zeta = 0.5\), \(\omega_n = 10\,\mathrm{rad/s}\), still gives \(t_s \approx 0.80\,\mathrm{s}\) and \(t_r \approx 0.18\,\mathrm{s}\). Those times assume the second-order prototype. They do not imply that the phase margin is 45°.

## When a margin does not mean what it looks like

- **Two gain crossovers.** The phase-margin definition assumes a crossover you can point at. Read \(M_s\) when the Bode magnitude crosses 0 dB more than once.
- **Conditional stability.** The locus crosses the critical point at two gains. A “gain margin of 10 dB” upward can coexist with instability if the gain falls.
- **Open-loop unstable plants.** Quote \(P\) next to \(N\). A Bode margin with \(P\) omitted is not the Nyquist test.
- **Right-half-plane cancellations.** Canceling an unstable pole with a controller zero hides it from \(L\) and leaves it in the closed loop. \(Z = N + P\) only counts poles that remain in the open-loop \(L\) you plotted.
- **Delay and extra poles.** Phase margin is exactly the delay margin only at one frequency: \(\Delta t_{\max} = \mathrm{PM}/\omega_c\) with PM in radians. It says nothing about a delay that also changes the magnitude.
- **Nonlinear gain.** A valve whose incremental gain doubles between 20% and 80% stroke consumes a factor-of-two gain margin without any retune.
- **Time-domain formulas.** Settling and rise-time records do not apply to a non-dominant, overdamped, or saturated response. A stable limit cycle is outside BIBO linear theory entirely.

## Limits and links

Gain and phase margins are SISO readings at a defined crossover. Sensitivity and complementary sensitivity assume unity feedback and sum to 1. The Nyquist record is a pole count. The root-locus record is an angle condition for positive gain. Lead and lag are linear compensators with the stated \(\alpha\) or \(\beta\). The power-decibel record is a neighbor of the margin-decibel record. The quadratic Lyapunov record is a state-space candidate, not a frequency margin. Settling, rise time, and bandwidth describe a second-order prototype after stability is already granted.

The loop map is in [Control systems overview](topic.html?id=control-systems-overview). Building \(G(s)\) is in [Transfer functions](topic.html?id=transfer-functions). PID as a particular \(C(s)\) is in [PID control](topic.html?id=pid-control). Frequency-response arithmetic uses [Complex numbers](topic.html?id=complex-numbers).
