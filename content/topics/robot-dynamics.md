---
id: robot-dynamics
title: Robot dynamics
domain: Robotics
status: outline
blurb: Modeling how robot mass, geometry, gravity, joint motion, and external loads
  determine required effort.
tags:
- dynamics
methodologies:
- lumped-dynamics
- conservation-laws
requires:
- robot-kinematics
- ordinary-differential-equations
equations:
- eq.robotics.manipulator_dynamics
- eq.mech.newtons_second
- eq.mech.kinetic_energy
- eq.robotics.jacobian
- eq.mech.natural_frequency_mass_spring
- eq.mech.impulse_momentum
- eq.mech.angular_momentum
- eq.mech.rigid_euler
- eq.mech.coriolis
- eq.mech.virtual_work
- eq.mech.kinetic_energy_rotation
- eq.mech.friction_coulomb
citations:
- cite.robotics-modern-robotics
- cite.robotics-modern-robotics-dynamics
---

# Robot dynamics

Robot dynamics answers how much joint effort a motion requires. This article writes the standard rigid-manipulator equation, shows which rigid-body laws sit underneath it, and marks the neighbors that share a name (Coriolis, natural frequency) without being the same formula.

Kinematics, which places the links without asking about force, is [Robot kinematics](topic.html?id=robot-kinematics). A geometric path that still needs a time law and a torque check is [Motion planning intro](topic.html?id=motion-planning-intro).

## The joint-space equation

For a rigid serial manipulator the joint-space model is

$$
M(q)\ddot{q} + C(q,\dot{q})\dot{q} + g(q) = \tau + J(q)^T F_{\mathrm{ext}}
$$

[eq.robotics.manipulator_dynamics]. \(M(q)\) is the inertia matrix, \(C(q,\dot{q})\dot{q}\) collects velocity-product torques, \(g(q)\) is gravity, \(\tau\) is the joint torque (or force, for a prismatic joint), and \(J(q)^T F_{\mathrm{ext}}\) maps an external wrench into joint coordinates. Assumptions: rigid links, ideal joints, and a single consistent choice of coordinates, frames, and generalized force. \(M\), \(C\), \(g\), and \(J\) belong to that choice. A numeric \(\tau\) from someone else’s frame convention is not a check of this equation.

At rest, \(\ddot{q} = 0\) and \(\dot{q} = 0\), so \(\tau = g(q) - J^T F_{\mathrm{ext}}\). Holding torque is a statics problem. During a fast move the inertia term and the velocity-product term are the same order as gravity or larger. A gravity-compensation feedforward removes only \(g(q)\). It does not cancel \(M\ddot{q}\).

The map used on the external-force term is the geometric Jacobian

$$
\dot{x}=J(q)\,\dot{q}
$$

[eq.robotics.jacobian], for differentiable kinematics. The velocity form is what the transpose is the dual of: power \(\tau \cdot \dot{q}\) matches \(F_{\mathrm{ext}} \cdot \dot{x}\) when \(\tau\) includes \(J^T F_{\mathrm{ext}}\) with the sign convention of the recorded dynamics. If the Jacobian is built from a different point or a different angle order than \(F_{\mathrm{ext}}\), the transpose term is a unit error, not a small modeling residual.

## Point-mass and rigid-body pieces

Newton’s second law for a constant mass in an inertial frame is

$$
\vec{F} = m\,\vec{a}
$$

[eq.mech.newtons_second]. It is the translational balance on a particle or on a mass center. It does not, by itself, write \(M(q)\). You still have to express every link acceleration in the joint coordinates. Open-system mass flow (a conveyor, a spraying process) violates the constant-mass assumption.

Translational kinetic energy of that mass center is

$$
T = \frac{1}{2} m v^{2}
$$

[eq.mech.kinetic_energy], at ordinary speeds, with no rotational term included. Rotational kinetic energy about a fixed or principal axis is

$$
K=\tfrac{1}{2}I\omega^{2}
$$

[eq.mech.kinetic_energy_rotation]. A link has both if its mass center is moving and the body is spinning. The manipulator inertia \(M(q)\) is the object that packages both contributions so that the kinetic energy is \(\tfrac{1}{2}\dot{q}^T M(q)\dot{q}\). That quadratic form is the reason \(M\) is symmetric and positive definite for a real robot; the two energy records are the scalar special cases.

Angular momentum of a particle about a chosen point is

$$
\mathbf{H}=\mathbf{r}\times m\mathbf{v}
$$

[eq.mech.angular_momentum]. The torque about that point equals \(\dot{H}\) when the point is fixed or is the mass center. This is the bridge from [eq.mech.newtons_second] to a joint torque, and it is still a particle statement. A body with size needs the angular momentum of a rigid body, not only \(r \times mv\).

The principal-axis Euler component is

$$
M_1=I_1\dot{\omega}_1-(I_2-I_3)\omega_2\omega_3
$$

[eq.mech.rigid_euler], for a rigid body and principal axes. For a single fixed-axis joint, \(\omega_2 = \omega_3 = 0\), and the equation collapses to \(M_1 = I_1 \dot{\omega}_1\). That is the one-joint version of \(M\ddot{q} = \tau\). The product term is real on a body that spins about more than one principal axis (a reaction wheel assembly, a free-floating base). Do not drop it because the manipulator formula already has a \(C\) term; \(C\) is the joint-coordinate version of the same velocity coupling, derived for the chain, not a license to ignore Euler on a body you model separately.

## Neighbors that are not the manipulator formula

Three recorded formulas are easy to force into the manipulator equation and do not belong there as substitutions.

The undamped natural frequency of a translational mass–spring is

$$
\omega_n=\sqrt{\frac{k}{m}}
$$

[eq.mech.natural_frequency_mass_spring]. It assumes a linear spring and defines \(\omega_n\) with damping omitted. A rigid-link \(M(q)\) has no \(k\). The formula becomes relevant when a joint or a link is given a stiffness and you ask how the first flexible mode sits relative to the control bandwidth. A torsional joint uses stiffness over inertia under an analogous square root; that torsional form is not this record. State which oscillator you mean.

Coriolis acceleration in a rotating frame is

$$
\mathbf{a}_{\mathrm{Cor}}=2\boldsymbol{\omega}\times\mathbf{v}_{\mathrm{rel}}
$$

[eq.mech.coriolis]. It is a kinematic acceleration, assumed from rotating-frame kinematics. The \(C(q,\dot{q})\dot{q}\) term in the manipulator equation is a generalized force from velocity products in the chosen coordinates. The shared name is historical. Substituting \(2\omega \times v\) for \(C\dot{q}\) is a category error. Use the rotating-frame formula when you differentiate vectors in a link frame. Use \(C\) when you already have the joint-space model.

Coulomb friction is a bound,

$$
F_f\le\mu N
$$

[eq.mech.friction_coulomb], for a dry contact. The ideal manipulator equation has no friction term. A real gearbox adds Coulomb and viscous friction to the left-hand side or subtracts them from the torque the link actually receives. The inequality is a limit, not a signed force; the sign opposes the slipping velocity, and at zero speed the force is whatever value inside the bound statics requires, up to \(\mu N\).

An impact is an impulse, not a sample of the ODE:

$$
\int F\,dt=\Delta p
$$

[eq.mech.impulse_momentum], with \(F\) the resultant external force. Use it for a brief contact (a gripper bump, a foot strike) when the force history is unknown and the velocity jump is the quantity you can check. It does not replace \(M\ddot{q}\) during the continuous move between contacts.

Static equilibrium with ideal constraints is

$$
\delta W=\sum\mathbf{F}\cdot\delta\mathbf{r}=0
$$

[eq.mech.virtual_work]. It is a static statement. It recovers \(g(q) = \tau + J^T F_{\mathrm{ext}}\) at \(\dot{q} = \ddot{q} = 0\), which is the rest case of the manipulator equation. It does not see inertia or \(C\).

## Order of magnitude for a small arm

| Term | When it dominates | Scale to expect | Basis |
|---|---|---|---|
| Gravity \(g(q)\) | Slow moves, extended horizontal links | Payload weight times a lever of tenths of a metre | \(mg\) times link length |
| Inertia \(M\ddot{q}\) | Short, aggressive point-to-point moves | Comparable to gravity or several times it | Mass and the angular acceleration you commanded |
| Velocity products | High speed in a bent posture | Often smaller than gravity on a small arm; large on a fast long arm | Grows with speed squared |
| Coulomb friction | Reversal, low speed | A fraction of holding torque up to a large fraction in a stiff gearbox | \(\mu N\) at the bearing or catalog drag torque |
| External wrench | Contact tasks | Whatever the process applies, mapped by \(J^T\) | Process force, not the robot catalog |

These are comparison guides for a bench-sized arm. A 100 kg industrial axis shifts every row. Compute the terms; do not promote the table to a design load.

## **Checkable example**

A single revolute joint swings a point mass \(m = 1.5\,\mathrm{kg}\) at \(r = 0.40\,\mathrm{m}\) in a vertical plane. The moment of inertia about the joint for that point mass is \(I = mr^2 = 0.24\,\mathrm{kg\,m^2}\). Rotational kinetic energy at \(\omega = 3.0\,\mathrm{rad/s}\) is

\[
K = \tfrac{1}{2}(0.24)(3.0)^2 = 1.08\,\mathrm{J},
\]

by [eq.mech.kinetic_energy_rotation]. Translational speed of the mass at that spin is \(v = \omega r = 1.2\,\mathrm{m/s}\), and

\[
T = \tfrac{1}{2}(1.5)(1.2)^2 = 1.08\,\mathrm{J}
\]

by [eq.mech.kinetic_energy]. The match is the check that a point mass has one energy, counted once. A rigid body with extent would add a spin about its own mass center on top of the mass-center term; this example has nowhere to put that second term.

At rest in the horizontal position the gravity force is \(mg = 1.5 \times 9.81 = 14.7\,\mathrm{N}\) by [eq.mech.newtons_second] with \(a = 0\) and the constraint forces omitted from this particular sum — the weight itself is \(mg\). The joint torque that balances the moment is \(\tau_g = mgr = 14.7 \times 0.40 = 5.89\,\mathrm{N\,m}\). With \(\dot{q} = \ddot{q} = 0\) and no external wrench, the manipulator equation reduces to \(\tau = g(q)\), so the holding command is 5.89 N·m.

Accelerate at \(\alpha = 4.0\,\mathrm{rad/s^2}\) about the same fixed axis while horizontal. Euler’s equation with \(\omega_2 = \omega_3 = 0\) gives \(M = I\alpha = 0.24 \times 4.0 = 0.96\,\mathrm{N\,m}\). Superposed on gravity,

\[
\tau = 0.96 + 5.89 = 6.85\,\mathrm{N\,m}.
\]

Assumptions: planar, point mass, principal axis fixed, no friction, angle measured from the horizontal so the moment arm of weight is the full \(r\). At a vertical posture the gravity moment is zero and the same acceleration costs 0.96 N·m. That configuration dependence is \(g(q)\), not a change in \(I\).

Friction bound: \(\mu = 0.15\), bearing load \(N = 40\,\mathrm{N}\), so \(F_f \le 6\,\mathrm{N}\). At a friction radius of 15 mm the torque bound is \(0.09\,\mathrm{N\,m}\), about 1% of the 6.85 N·m move. Ignoring it is reasonable here and unreasonable if the catalog drag is a large fraction of \(\tau_g\).

Impulse check, separate event: a 40 N contact lasting 0.015 s delivers \(0.60\,\mathrm{N\,s}\). On the 1.5 kg mass, \(\Delta v = 0.40\,\mathrm{m/s}\) if that impulse is the resultant in the velocity direction. This uses [eq.mech.impulse_momentum] and is not a sample of the continuous \(\tau\).

A flexible joint of translational analogy is the neighbor, not this arm: a 2 kg mass on a 200 N/m spring has \(\omega_n = \sqrt{200/2} = 10\,\mathrm{rad/s}\) by [eq.mech.natural_frequency_mass_spring]. That number does not enter \(M(q)\) for the rigid model above.

Rotating-frame check, also a neighbor: \(\omega = 2\,\mathrm{rad/s}\) and a perpendicular \(v_{\mathrm{rel}} = 0.5\,\mathrm{m/s}\) give \(|a_{\mathrm{Cor}}| = 2 \times 2 \times 0.5 = 2\,\mathrm{m/s^2}\). That acceleration is [eq.mech.coriolis]. It is not \(C(q,\dot{q})\dot{q}\).

## When the rigid model does not apply

- **Flexible links or joints.** The single \(M(q)\) misses the structural mode. The mass–spring record is a reminder that a frequency exists, not a correction term you add to \(\tau\).
- **Backlash and friction.** Ideal joints have neither. Coulomb’s bound is an extra inequality; stiction at reversal is where a gravity-compensated arm still sticks.
- **Actuator dynamics.** Motor inductance, current limits, and gearbox compliance sit between the amplifier command and \(\tau\). The equation assumes \(\tau\) is applied to the link.
- **Changing mass.** A grasped part changes \(M\) and \(g\). The constant-mass Newton record does not cover a pour or a leak.
- **Impacts.** Use impulse for the jump and the ODE between contacts. One smooth \(M\ddot{q}\) through the collision overstates the peak force or hides it, depending on the time step.
- **Wrong frame on \(F_{\mathrm{ext}}\).** A sensor wrench in the tool frame must match \(J\). A transpose with a mismatched point invents a torque.
- **Linearization.** The equation is nonlinear in \(q\) and \(\dot{q}\). A state-space \(A\) matrix from one posture is local.

Virtual work will confirm a static posture and will agree with a bad dynamic model at rest. Check a known acceleration, not only the hold.

## Limits and links

The manipulator equation assumes rigid links and ideal joints in one consistent coordinate set. Newton’s law and the two kinetic-energy records are the particle and fixed-axis pieces inside that inertia. Euler’s principal-axis component reduces to \(I\alpha\) on a fixed axis. Virtual work is the static case. Impulse is a collision balance. Coulomb friction, the translational natural frequency, and rotating-frame Coriolis acceleration are neighbors with their own assumptions; they are not substitutions for \(M\), \(C\), or \(g\).

Pose and \(J\) are built in [Robot kinematics](topic.html?id=robot-kinematics). Paths that this torque must be able to track are in [Motion planning intro](topic.html?id=motion-planning-intro). Differential-equation form is in [Ordinary differential equations](topic.html?id=ordinary-differential-equations). A one-degree oscillator used as a flexibility check is in [Vibrations intro](topic.html?id=vibrations-intro).
