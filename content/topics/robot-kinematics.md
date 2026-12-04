---
id: robot-kinematics
title: Robot kinematics
domain: Robotics
status: outline
path: articles/robot-kinematics.html
blurb: Mapping joint coordinates to robot pose and solving for configurations that
  achieve a desired task.
tags:
- kinematics
- transforms
methodologies:
- linear-algebra-methods
requires:
- robotics-overview
- linear-algebra
- trigonometry
equations:
- eq.robotics.homogeneous_transform
- eq.robotics.jacobian_velocity
- eq.robotics.forward_kinematics
- eq.robotics.jacobian
- eq.robotics.inverse_kin_idea
- eq.robotics.dh_transform
- eq.robotics.manipulability
- eq.robotics.joint_limit
- eq.robotics.dh_a_alpha
- eq.robotics.jacobian_singularity
- eq.robotics.ik_damped_least_squares
citations:
- cite.robotics-modern-robotics
---

# Robot kinematics

Kinematics maps joint coordinates to pose, and pose back to joints, without using force. This article answers how a rigid pose is written, how serial forward kinematics multiplies those poses, what the Jacobian and its determinant say locally, and how a damped inverse behaves when the arm is near a singularity.

Forces and torques that realize a velocity are in [Robot dynamics](topic.html?id=robot-dynamics). Searching a sequence of legal configurations is in [Motion planning intro](topic.html?id=motion-planning-intro). The stack around both is in [Robotics overview](topic.html?id=robotics-overview).

## A pose is a rotation and a translation

A rigid displacement in homogeneous coordinates is

$$
T = \begin{bmatrix} R & p \\ 0_{1\times 3} & 1 \end{bmatrix}
$$

[eq.robotics.homogeneous_transform]. \(R\) is a \(3\times 3\) rotation, \(p\) is the translation of the frame origin, and the bottom row is \([0\ 0\ 0\ 1]\). Assumptions: \(R\) is orthonormal with determinant \(+1\), and both frames are right-handed with the same unit convention. A reflection (\(\det R = -1\)) is not a rigid motion this record describes.

The same layout is recorded again as

$$
T=\begin{bmatrix}R&p\\0&1\end{bmatrix}
$$

[eq.robotics.dh_transform], under the assumption of rigid frames. The two records are one object. Use either when you compose link frames. Composition is matrix multiplication, and the order is the order of the frames. Reversing a product inverts the displacement.

Forward kinematics is the map that results from that product:

$$
x=f(q)
$$

[eq.robotics.forward_kinematics], given a known kinematic model. For a serial arm, \(f\) is the tool frame expressed in the base after multiplying joint transforms. \(x\) may mean a full pose or a position, depending on the task; say which. The record does not pick a Denavit–Hartenberg convention. Whichever convention you pick, document it and test it on a pose you can measure with a tape and a square.

## Denavit–Hartenberg parameters

Classic DH assigns each link a set

$$
a_i,\ \alpha_i\ \text{fixed};\ d_i,\ \theta_i\ \text{joint}
$$

[eq.robotics.dh_a_alpha], under the standard DH assignment. \(a_i\) is the link length and \(\alpha_i\) the link twist; both are fixed by the hardware. \(d_i\) and \(\theta_i\) are the joint parameters along and about the joint axis. For a revolute joint, \(\theta_i\) moves and \(d_i\) is a fixed offset. For a prismatic joint, \(d_i\) moves and \(\theta_i\) is fixed. The record’s wording groups \(d\) and \(\theta\) as the joint-associated pair; it does not mean both are simultaneously free on one joint.

A common modeling error is to mix modified DH (Craig) with standard DH and keep the same \(a, \alpha, d, \theta\) numbers. The homogeneous matrix that consumes those numbers is different. The pose records above still hold; the parameter meanings do not survive the mix.

Joint travel is clipped by

$$
q_{\min}\le q\le q_{\max}
$$

[eq.robotics.joint_limit], as independent bounds. A pose that is reachable in \(f(q)\) and outside these bounds is not a legal command. Coupled limits (hoses, self-collision) are extra inequalities.

## Inverse kinematics

The inverse problem asks for

$$
q=f^{-1}(x)
$$

[eq.robotics.inverse_kin_idea]. Existence is an assumption, not a result, and several \(q\) can share one \(x\). A target past the summed link lengths has no solution. A target inside the workspace of a 6-axis wrist-partitioned arm often has a finite set (elbow, shoulder, wrist flips). A redundant arm has a continuum. A numerical solver returns one local solution from a seed, or it fails. Failure can mean “outside the workspace” or “bad seed.” Those are different, and the idea-level equation does not distinguish them.

Substitute any candidate back into \(f(q)\) and compare with \(x\) in stated units and a stated tolerance. That check catches a wrong branch and a wrong frame. It does not prove uniqueness.

## Jacobian, rank, and manipulability

Differentiating \(f\) gives the same first-order map in two records:

$$
\dot{\mathbf{x}} = J(\mathbf{q})\,\dot{\mathbf{q}}
$$

[eq.robotics.jacobian_velocity] and

$$
\dot{x}=J(q)\,\dot{q}
$$

[eq.robotics.jacobian]. Both assume differentiable kinematics. They are one linear map, written with and without bold symbols. \(J\) depends on \(q\). A Jacobian computed at the wrong posture is the wrong gain from joint rate to tool rate.

For a square Jacobian the singular postures are

$$
\det(J)=0
$$

[eq.robotics.jacobian_singularity]. The record assumes a square \(J\). At those postures the arm loses an instantaneous task direction: some \(\dot{x}\) has no \(\dot{q}\), and nearby postures need very large joint rates for a modest tool speed. A rectangular Jacobian (a redundant arm, or a position-only task) loses rank without a single determinant; the square test does not apply until you choose a square subsystem.

Yoshikawa manipulability compresses the local geometry to a scalar

$$
w=\sqrt{\det(JJ^{T})}
$$

[eq.robotics.manipulability]. For a square \(J\), \(w = |\det J|\). The record assumes a Jacobian shaped so that \(JJ^T\) is the Gram matrix of interest (a “fat” or square \(J\) in the usual layout of task rows and joint columns). \(w = 0\) is the same singularity as \(\det J = 0\) in the square case. A small \(w\) is a warning, not a torque limit. Units of \(w\) follow the units inside \(J\) and are awkward to compare across robots; compare \(w\) along one path of one robot.

## Damped least squares

Near a singularity the plain inverse amplifies \(\dot{x}\) into a large \(\dot{q}\). The damped map is

$$
\dot{q}=J^{T}(JJ^{T}+\lambda^{2}I)^{-1}\dot{x}
$$

[eq.robotics.ik_damped_least_squares]. It assumes a local linearization: \(J\) and \(\dot{x}\) at the current instant. \(\lambda = 0\) recovers the pseudoinverse on the range of \(J\). A nonzero \(\lambda\) adds \(\lambda^2\) to every eigenvalue of \(JJ^T\) before the inverse, so a near-zero singular value cannot produce an unbounded joint rate. The tool then fails to track \(\dot{x}\) exactly. That bias is the price of a finite \(\dot{q}\). \(\lambda\) is a length-scale choice in the mixed units of \(J\); it is not a physical damping coefficient of the arm.

The formula is a rate solver. Integrating \(\dot{q}\) forward is differential inverse kinematics. It drifts. A position correction from \(x_{\mathrm{desired}} - f(q)\) belongs in \(\dot{x}\) if you need the pose error to stay bounded. The recorded equation does not add that correction for you.

## Workspace, in one paragraph

Reachable workspace is the set of positions \(f(q)\) as \(q\) runs over the joint limits. Dexterous workspace is the smaller set where the tool can also take a required range of orientations. A point that is reachable at one wrist angle and not at another is a failure of the task, not a failure of the position formula. Joint limits cut both sets. Singular surfaces inside the workspace are reachable and still locally undexterous in the sense of \(\det J = 0\).

## Order-of-magnitude geometry

| Item | Typical figure | Basis |
|---|---|---|
| Small desktop arm reach | a few hundred millimetres | Link lengths you can add by hand |
| Industrial arm reach | about 0.5–3 m | Vendor envelope for that payload class |
| Angular joint resolution of a good encoder | well below 0.1° at the joint, before compliance | Encoder counts; compliance dominates the tool |
| Tool error from a 0.5° joint error at 0.8 m | on the order of 7 mm | Arc length \(r\theta\) with \(\theta\) in radians |
| Self-motion of a redundant arm | a continuum at fixed tool pose | The inverse-kinematics record allows many solutions |

The arc-length row is a first-order estimate from the Jacobian’s position rows, useful as a tolerance budget and blind to wrist orientation.

## **Checkable example**

Planar arm, \(L_1 = L_2 = 0.30\,\mathrm{m}\), \(\theta_1 = 0\), \(\theta_2 = \pi/2\). The tool position from forward kinematics of this standard planar model is

\[
x = L_1 + L_2\cos\theta_2 = 0.30\,\mathrm{m}, \qquad y = L_2\sin\theta_2 = 0.30\,\mathrm{m}.
\]

The arithmetic is \(x = f(q)\) for this arm, [eq.robotics.forward_kinematics]. Full extension would be 0.60 m; the radial distance here is \(\sqrt{0.30^2+0.30^2} = 0.424\,\mathrm{m}\), inside the reachable annulus. Elbow-up and elbow-down are the two inverses of a nearby target; this particular \(q\) is one of them. The homogeneous picture of the second link, rotation by \(90^\circ\) and translation of the first link along \(x\), is an instance of [eq.robotics.homogeneous_transform] with

\[
R = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad p = \begin{bmatrix} 0.30 \\ 0 \\ 0 \end{bmatrix}\ \mathrm{m}
\]

for a pure \(z\)-rotation by \(+90^\circ\) followed by the interpretation that the second origin sits at the end of link 1. \(\det R = 1\) and the columns are orthonormal, which is the assumption that makes \(R\) a rotation.

The planar Jacobian at this posture is

\[
J = \begin{bmatrix} -0.30 & -0.30 \\ 0.30 & 0 \end{bmatrix}\ \mathrm{m/rad}.
\]

\(\det J = 0.09\,\mathrm{m^2}\), so the posture is not singular [eq.robotics.jacobian_singularity]. Manipulability \(w = |\det J| = 0.09\) in these units [eq.robotics.manipulability]. At \(\theta_2 = 0\), the two columns become parallel and \(\det J = 0\): full extension, loss of radial rate.

Damped rate solve, scalar illustration of the same formula. \(J = 0.20\,\mathrm{m/rad}\), \(\dot{x} = 0.04\,\mathrm{m/s}\), \(\lambda = 0.10\,\mathrm{m/rad}\).

\[
\dot{q} = \frac{0.20}{0.20^2 + 0.10^2}\,(0.04) = \frac{0.20}{0.05}\times 0.04 = 0.16\,\mathrm{rad/s}.
\]

The undamped inverse is \(0.04/0.20 = 0.20\,\mathrm{rad/s}\). Damping lowered the joint rate and will miss some of \(\dot{x}\). Repeat at a near-singular \(J = 0.02\,\mathrm{m/rad}\) with the same \(\lambda\) and \(\dot{x}\):

\[
\dot{q} = \frac{0.02}{0.0004 + 0.01}\times 0.04 \approx 0.077\,\mathrm{rad/s},
\]

against an undamped \(2.0\,\mathrm{rad/s}\). That collapse of the commanded rate is the point of [eq.robotics.ik_damped_least_squares]. \(\lambda\) was chosen as a round number for the arithmetic, not identified from a robot.

Joint box: \(\theta_2 = \pi/2 \approx 1.57\) lies inside \(-\pi \le \theta \le \pi\). A command of \(\theta_2 = 3.30\,\mathrm{rad}\) does not, by [eq.robotics.joint_limit].

## When the rigid kinematic model does not apply

- **Compliance and backlash.** The encoder \(q\) and the link pose disagree under load. Forward kinematics of the encoder then mis-states the tool. Dynamics and a stiffness model own that error.
- **Wrong DH flavor or frame order.** The pose matrix records stay true and the numerical \(T\) is still wrong.
- **Square singularity test on a non-square \(J\).** Use rank of \(J\), not \(\det J\), when the matrix is not square.
- **Integrated rate IK without a position loop.** The damped update tracks the linearization and drifts from \(f(q) = x\).
- **Orientation lerped as a vector.** Not covered by the position Jacobian you may have written for \((x, y)\) only. Add the angular rows or stop claiming orientation.
- **Joint limits treated as soft.** The inequality is a hard admissible set for the model. A drive that allows a little past the catalog stop is a different limit, write it down.
- **Calibration.** Nominal \(a_i\) and a real arm after a crash are different forward maps. Re-identify before using \(f(q)\) as metrology.

## Limits and links

Homogeneous transforms assume a proper rotation. The two pose records are the same matrix. DH parameters follow the standard assignment, with \(a\) and \(\alpha\) fixed by the link and \(d, \theta\) joint-associated. Forward kinematics needs a known model. The inverse record is an existence statement that allows several solutions. The two Jacobian records are one velocity map. Singularities for a square \(J\) are \(\det J = 0\). Manipulability is \(\sqrt{\det(JJ^T)}\). Damped least squares is a local rate solver. Joint limits in the recorded inequality are independent.

Effort along these motions is in [Robot dynamics](topic.html?id=robot-dynamics). Sequences of configurations are in [Motion planning intro](topic.html?id=motion-planning-intro). The linear algebra under \(J\) and \(R\) is in [Linear algebra](topic.html?id=linear-algebra), and the angle arithmetic is in [Trigonometry](topic.html?id=trigonometry).
