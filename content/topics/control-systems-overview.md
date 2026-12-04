---
id: control-systems-overview
title: Control systems overview
domain: Controls
status: outline
path: articles/control-systems-overview.html
blurb: Feedback loops, plant models, and performance specs.
tags:
- controls
- overview
methodologies:
- feedback-control
- lumped-dynamics
requires:
- ordinary-differential-equations
- complex-numbers
equations:
- eq.controls.unity_feedback_closed_loop
- eq.controls.open_loop_l
- eq.controls.pid_parallel
- eq.controls.settling_time_2pct
- eq.controls.state_space
- eq.controls.lyapunov_idea
- eq.controls.nyquist_encirclements
concepts:
- concept.feedback_loop
citations:
- cite.wikipedia-control-theory
sources:
- title: Wikipedia — Control theory
  url: https://en.wikipedia.org/wiki/Control_theory
  note: Survey
- title: MIT OCW — Feedback control systems
  url: https://ocw.mit.edu/search/?q=feedback+control
  note: Course materials
---

# Control systems overview

A control system drives a plant — a motor, a thermal mass, a level, a chemical reactor, a vehicle — toward a commanded behavior and corrects the error it measures. This article answers what a single feedback loop computes, which two linear plant forms are in routine use, which time-domain numbers count as a specification, and where the linear picture stops being a design basis.

The loop is a signal path with a defined sign. A reference \(r\) is compared with a measured output \(y\). The error \(e = r - y\) enters a controller. The controller output \(u\) is the command to the actuator. The plant responds, disturbances enter, and the sensor returns \(y\). That structure is the feedback loop. Everything quantitative below is a model of one SISO (single-input, single-output) loop of that kind.

## What the closed loop computes

For unity negative feedback the closed-loop map from reference to output is

$$
T(s) = \frac{C(s) G(s)}{1 + C(s) G(s)}
$$

[eq.controls.unity_feedback_closed_loop]. \(C(s)\) is the controller, \(G(s)\) is the plant, and \(s\) is the Laplace variable. The record assumes a single SISO loop, compatible linear time-invariant (LTI) models, and a sensor path of gain 1. A sensor transfer function \(H(s)\) other than 1 changes the algebra; do not drop \(H\) into this formula.

The product that appears in both numerator and denominator is the open-loop (loop) transfer

$$
L(s) = C(s) G(s)
$$

[eq.controls.open_loop_l]. The same assumptions apply: unity sensor path, SISO cascade of controller and plant. \(L\) is the object Bode, Nyquist, and margin calculations use. \(T\) is the object that maps a reference step into the output you plot. They are not interchangeable: a large \(L\) makes \(T\) near 1 at that frequency, which is the point of high loop gain, and it also makes the loop sensitive to how \(L\) winds around the point \(-1\).

Disturbance rejection and sensor-noise response are different maps that share the same \(L\). This overview does not expand them; the sensitivity functions live with [Stability and margins](topic.html?id=stability-margins). Block-diagram algebra for building \(G(s)\) itself lives with [Transfer functions](topic.html?id=transfer-functions).

## Two plant representations

Most textbook loops start from a transfer function \(G(s)\), the input–output map under zero initial conditions. The same linear physics can be written as a state-space model

$$
\dot{x}=Ax+Bu,\quad y=Cx+Du
$$

[eq.controls.state_space]. \(x\) is the state vector, \(u\) the input, \(y\) the output, and \(A,B,C,D\) are constant matrices. The assumption is linear time-invariance. Initial conditions live in \(x(0)\). A transfer function hides them. Use the state form when the design needs observers, nonzero initial conditions, or more than one internal energy storage that you intend to keep visible (position and velocity, temperature and a wall node, current and speed).

The two forms describe one LTI plant only when the state model is built from the same physics as \(G(s)\). Canceling a mode between a numerator and a denominator removes it from \(G(s)\) and can leave it inside \(A\). If that mode is unstable, the transfer function looks fine and the state model does not. Keep the cancellation explicit.

## A controller you can write in time

The parallel ideal PID law in the time domain is

$$
u=K_p e+K_i\int e\,dt+K_d\dot{e}
$$

[eq.controls.pid_parallel]. \(K_p\), \(K_i\), and \(K_d\) are proportional, integral, and derivative gains. The record is an ideal continuous law: no derivative filter and no anti-windup. It is the time-domain twin of the Laplace PID used in the PID article, under the same ideal-parallel assumptions. Tuning, the ISA gain set, saturation, and delay compensation are developed in [PID control](topic.html?id=pid-control). Here the law is only the concrete \(C\) that closes \(L = CG\).

Proportional action scales the current error. Integral action removes a constant offset by accumulating error, and it is also the term that winds up when the actuator sits on a stop. Derivative action reacts to the slope of the error and amplifies high-frequency sensor noise. A plant that needs only a stiffer gain does not need all three terms.

## Specifications that survive a step test

A step response is summarized by rise time, overshoot, and settling time. For a dominant underdamped second-order pair the 2% settling time is approximately

$$
t_s\approx\frac{4}{\zeta\omega_n}
$$

[eq.controls.settling_time_2pct]. \(\zeta\) is the damping ratio and \(\omega_n\) is the undamped natural frequency in rad/s. The record assumes those two poles dominate and the pair is underdamped. The factor 4 is the \(e^{-\zeta\omega_n t}\) envelope reaching about 2%, not a measurement of a higher-order loop. Zeros, extra poles, and a nonzero feedthrough \(D\) move the real settling time.

| Spec | What it fixes | Order of magnitude | Basis |
|---|---|---|---|
| Current / torque loop | Electrical and inner-motor dynamics | Hundreds of hertz to a few kilohertz | Electrical time constants and PWM update rates on industrial drives |
| Position servo | Mechanics plus the inner loop | A few hertz to a few tens of hertz | Inertia, stiffness, and a sample rate several times the desired bandwidth |
| Flow / pressure | Valve and fluid volume | Tenths of a hertz to a few hertz | Actuator stroke time and line volume |
| Temperature / composition | Energy or mass storage | Hundredths of a hertz to a few tenths | Thermal mass or residence time; often slower than the sensor filter |

These bands are planning numbers, not guarantees. A temperature loop on a small heater can be faster than a large furnace by two orders of magnitude. The specification that matters is the one written on the plant you have: allowed overshoot, settling window, and steady offset, each with units.

Bandwidth is the companion frequency-domain spec. It is not in the settling-time record. A rough consistency check for a dominant second-order loop is that settling near \(4/(\zeta\omega_n)\) and a closed-loop bandwidth on the order of \(\omega_n\) describe the same speed. Use that only as a cross-check, then compute the bandwidth from the closed-loop model.

## Stability, stated as a count and as a candidate

Frequency-domain stability of the loop is summarized by the Nyquist relation

$$
Z=N+P
$$

[eq.controls.nyquist_encirclements]. \(P\) is the number of open-loop right-half-plane poles, \(N\) is the encirclement count of the critical point for the standard Nyquist contour (clockwise in the convention that makes this sum hold), and \(Z\) is the number of closed-loop right-half-plane poles. The assumption is that standard contour. Open-loop stable means \(P = 0\). Then \(N = 0\) is the closed-loop stability condition. An unstable plant does not get a free pass from “the Bode plot looks smooth”: \(P\) has to be counted. Gain and phase margins are local thickenings of this idea and are easy to misread when \(N\) is not zero. They are treated in [Stability and margins](topic.html?id=stability-margins).

A state-space stability argument often starts from a quadratic candidate

$$
V(x)=x^{T}Px,\quad P=P^{T}>0
$$

[eq.controls.lyapunov_idea]. \(P\) is symmetric positive definite, so \(V\) is positive for every \(x \neq 0\). The record is only the candidate, in continuous time. It does not by itself prove stability. The derivative of \(V\) along \(\dot{x} = Ax\) still has to be shown negative definite. A positive \(V\) with a positive derivative describes an unstable system just as cleanly.

## BIBO, equilibrium, and the linear map

Bounded-input bounded-output (BIBO) stability means every bounded input produces a bounded output. For a rational proper transfer function this is the same statement as “every pole has a negative real part,” provided there are no hidden unstable cancellations. State stability (every eigenvalue of \(A\) in the open left half-plane) is stronger when the realization contains modes that the transfer function canceled.

Equilibrium is the constant \((x, u, y)\) the loop is built to hold. A regulator drives \(y\) to a constant reference against a constant disturbance. A servo follows a moving reference. The linear model is written about an equilibrium: \(x\), \(u\), and \(y\) in the equations above are deviations if the true plant is nonlinear and has been linearized. Gains designed on deviations are then applied to the deviation variables, not to the raw absolute command, unless the equilibrium input is added back as a feedforward bias.

## Closing a numeric loop

Take \(G(s) = 1/(2s+1)\) and a proportional controller \(C(s) = 9\). Then \(L(s) = 9/(2s+1)\) by the open-loop record. Unity feedback gives

\[
T(s) = \frac{9}{2s+1+9} = \frac{9}{2s+10} = \frac{0.9}{0.2s+1}.
\]

The algebra is [eq.controls.unity_feedback_closed_loop]. The open-loop time constant is 2 s. The closed-loop time constant is 0.2 s, ten times faster, and the steady gain is 0.9 rather than 1. A unit reference therefore settles near 0.9, not 1. The missing tenth is the offset of a proportional loop on a plant whose static gain is finite. Integral action, not a larger story about \(T(s)\), is what removes it. The arithmetic assumes the proportional \(C\) really is 9 in the units of \(u\) per unit of \(e\), and that the actuator can deliver the implied \(u\).

If the same plant is driven by the parallel PID law, the integral term is the piece that moves the steady gain of \(T\) to 1, provided the loop remains stable and the actuator does not sit in saturation. Gains are not chosen in this overview; the PID article owns that calculation.

## Cascade loops and feedforward

A position servo is usually three loops, not one. An inner current or torque loop closes around the motor electrical dynamics. A speed loop closes around that inner closed loop. A position loop closes around the speed loop. Each loop has its own error and its own \(C\). The unity-feedback formula applies to a loop only after the inner loops are replaced by their closed-loop map, and only while those inner loops stay in the linear range.

A usable separation in industrial drives is that each inner bandwidth is several times the next outer bandwidth. The basis is practical, not a theorem: the outer designer then treats the inner loop as a fast gain instead of as extra dynamics. If the loops are close in speed, the substitution is wrong and the outer \(G(s)\) must keep the inner poles.

Feedforward adds a command computed from the reference model — acceleration torque, or a valve position from a flow setpoint — and feedback corrects the residual. Feedforward does not appear in \(T = CG/(1+CG)\). It changes the command that feedback has to trim. A feedforward gain that is 20% high leaves a disturbance the feedback loop must reject. If that loop was tuned with no feedforward, the margins still apply to the feedback \(L\), and the tracking error moves.

## Units, sign, and the linearization point

\(T(s)\) is reproducible only with a short list of companions:

- Engineering units of \(r\), \(y\), and \(u\), including radians versus degrees and absolute versus gauge.
- The sign convention that makes the feedback negative. Positive plant gain with positive controller gain and a subtracted measurement is the \(1+CG\) case.
- The operating point at which a nonlinear plant was linearized, because \(K\) and \(\tau\) move with that point.
- Actuator limits, so a linear step that demands an illegal \(u\) is not mistaken for a \(T(s)\) prediction.
- Sample period, if the controller that will actually run is discrete. The continuous records in this article are not discrete designs.

A state-space model of the same plant needs the same list plus the meaning of each state. Otherwise \(A\) is a matrix without a test.

## Disturbance, noise, and the single map \(T\)

\(T\) predicts the output of a reference change. It does not predict a load torque, a heat leak, or a noisy sensor. High loop gain, meaning large \(|L|\) at the disturbance frequency, is what rejects an output disturbance. The same high gain passes sensor noise into \(u\). The quantitative split between those two paths is the sensitivity pair in [Stability and margins](topic.html?id=stability-margins). The design consequence at overview level is already fixed: bandwidth is a compromise between disturbance rejection and noise, not a number to maximize.

A reference filter can slow the command so \(T\) is never asked to track a step the mechanics cannot follow. The filter is outside the four records that define \(L\) and \(T\). State that it exists when you compare a simulated \(T\) step with a hardware move that was rate-limited on purpose.

## **Checkable example**

Take a dominant underdamped pair with \(\zeta = 0.5\) and \(\omega_n = 8\,\mathrm{rad/s}\). The settling-time record gives

\[
t_s \approx \frac{4}{0.5 \times 8} = \frac{4}{4} = 1.0\,\mathrm{s}.
\]

The arithmetic uses [eq.controls.settling_time_2pct] under its stated assumptions: those two poles dominate, and the response is underdamped. A 2% band around the final value should be reached on the order of 1 s. A real loop with a zero near the poles, or with actuator saturation during the step, will not hit 1.0 s. The result is a model number with a one-digit basis, not a measured commissioning result.

The same numbers set a speed scale. \(\omega_n = 8\,\mathrm{rad/s}\) is about \(1.3\,\mathrm{Hz}\). That sits in the flow/pressure band of the table above and is slow for a current loop. If the hardware sample rate cannot run several times this speed, the continuous \(T(s)\) is the wrong implementation model; move to [Embedded control loops](topic.html?id=embedded-control-loops).

## When the linear loop does not apply

- **Saturation.** A valve at 100% or a current limit replaces \(u = C(e)\) with a constant. \(T(s)\) no longer describes the step. Integral action continues to integrate and must be clamped or the loop overshoots when the actuator comes off the stop.
- **Delay.** A transport delay or a computation delay adds phase that a low-order \(G(s)\) fitted without the delay does not contain. Margins computed from the delay-free \(L\) are then optimistic.
- **Nonlinearity.** Friction, backlash, a square-law valve, and magnetic saturation change gain with operating point. A single \(L(s)\) is local.
- **Wrong feedback sign or units.** Positive feedback around a positive plant is not the \(1 + CG\) formula. An error in engineering units (radians versus degrees, gauge versus absolute) scales \(K_p\) by a constant you did not choose.
- **MIMO coupling.** Two loops that share a plant are not two copies of \(T(s)\). Detuning one loop can destabilize the other. The records here are SISO.
- **Unstable open loop.** \(P \neq 0\) in the Nyquist count. A gain margin read from a Bode chart without that count is incomplete.
- **Model class.** Distributed thermal systems, structural modes, and two-phase flow are only approximately a low-order \(G(s)\). The approximation band should be stated in hertz.

A loop that meets \(t_s\) in simulation and trips a current limit on the first hardware step has not been commissioned. Compare measured \(y\) with the model step before tightening gains.

Commissioning records that make the comparison meaningful:

- The reference amplitude and the operating point it was applied around.
- Whether the actuator command hit a limit during the transient.
- The sensor filter time constant, if one is in the loop and was omitted from \(G(s)\).
- The measured 2% time next to the model \(t_s\), with the same band definition.

A model that is fast and a plant that is slow usually means a missing lag or a unit error, not a reason to raise \(K_p\).

## Limits and links

The formulas in this article are SISO, LTI, and unity-feedback unless a record says otherwise. The settling-time factor applies to a dominant underdamped pair. The Lyapunov expression is a candidate function, and the Nyquist expression is a pole count on the standard contour.

Continue in [Transfer functions](topic.html?id=transfer-functions) for Laplace plants and block algebra, [PID control](topic.html?id=pid-control) for the three-term law and its tuning limits, and [Stability and margins](topic.html?id=stability-margins) for gain margin, phase margin, and sensitivity. The complex arithmetic those plots use is in [Complex numbers](topic.html?id=complex-numbers). Sampled implementation is in [Embedded control loops](topic.html?id=embedded-control-loops). Differential-equation plant models start from [Ordinary differential equations](topic.html?id=ordinary-differential-equations).
