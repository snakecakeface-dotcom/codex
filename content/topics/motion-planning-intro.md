---
id: motion-planning-intro
title: Motion planning intro
domain: Robotics
status: outline
blurb: Finding feasible, collision-free robot paths in configuration space under task
  constraints.
tags:
- planning
- cspace
methodologies:
- optimization-simulation
- computational-workflow
requires:
- robot-kinematics
- robotics-overview
citations:
- cite.robotics-modern-robotics
- cite.robotics-motion-planning
equations:
- eq.robotics.jacobian_velocity
- eq.robotics.path_length
- eq.robotics.forward_kinematics
- eq.robotics.inverse_kin_idea
- eq.robotics.trajectory_lerp
- eq.robotics.joint_limit
- eq.robotics.rrt_sample
---

# Motion planning intro

Motion planning chooses a path from a start state to a goal that the robot can occupy without collision and without breaking joint or task constraints. This article answers what configuration space is, how a geometric path is measured and interpolated, what a sampling step actually computes, and which kinematic maps are queries the planner calls rather than the planner itself.

The pose that belongs to a configuration is [Robot kinematics](topic.html?id=robot-kinematics). The forces required to move along a path are [Robot dynamics](topic.html?id=robot-dynamics). The system that wraps planning in sensing and control is [Robotics overview](topic.html?id=robotics-overview).

## Configuration is the planning state

A configuration \(q\) is a set of coordinates that fixes the robot. For a serial arm it is the joint vector. For a planar mobile robot it is often \((x, y, \theta)\). The forward map

$$
x=f(q)
$$

[eq.robotics.forward_kinematics] sends that vector to a task pose, under a known kinematic model. Planning in \(q\) lets a collision checker test every link, not only the tool point. A Cartesian goal can still be the thing the user asked for. The planner then either searches in configuration space for a \(q\) whose \(f(q)\) matches the goal, or searches in task space and repeatedly calls an inverse map.

The inverse idea is

$$
q=f^{-1}(x)
$$

[eq.robotics.inverse_kin_idea]. The record assumes a solution exists and allows several of them. A planar two-link arm reaches many interior points with elbow-up and elbow-down postures. Those are two configurations, two different swept volumes, and possibly only one of them clear of a fixture. An inverse routine that returns one \(q\) has not certified the other. Convergence from a seed is a local fact.

Joint coordinates are admissible only inside

$$
q_{\min}\le q\le q_{\max}
$$

[eq.robotics.joint_limit], applied componentwise under the assumption of independent bounds. A bound that depends on another joint (a cable loop, a self-collision limit that moves) is outside this inequality and has to be added as its own constraint.

## Free space and what “feasible” includes

Each configuration places every link in the workspace. Configurations that intersect an obstacle, the robot’s own body, or a keep-out zone are removed. What remains is free configuration space. Obstacles that look simple in the room become awkward sets in \(q\), because a single box can block many joint combinations.

Feasibility for execution is larger than geometric freeness:

| Constraint | Checked on | Typical scale | Basis |
|---|---|---|---|
| Joint position | Each \(q\) along the path | The mechanical stops, often near \(\pm \pi\) or a vendor travel | Hard stops and cable travel |
| Tool clearance | Link geometry via \(f(q)\) | Millimetres to centimetres of margin | Part tolerance plus localization error |
| Joint speed | \(\dot{q}\) after timing | Rad/s from the drive catalog | Actuator and gearbox ratings |
| Goal tolerance | \(f(q)\) versus the task | 0.1–1 mm for a rigid fixture; looser for a mobile base | Process requirement, not the planner default |

Speed and torque are not decided by a purely geometric planner. A path that is free and short can still demand a joint rate the drive cannot produce once a time law is attached.

Collision checking has a resolution. A segment that jumps farther than the thickness of a thin obstacle can step over it. The check interval has to be finer than the smallest feature you claim to avoid. That is a property of the checker, not of the path-length formula.

## Length and straight interpolation

A polyline through waypoints \(p_i\) has length

$$
L=\sum_{i}\|p_{i+1}-p_i\|
$$

[eq.robotics.path_length], in a Euclidean metric. The sum is the broken path, not the straight-line distance between the endpoints, and not a time. Units are the units of \(p\). If \(p\) is a configuration with mixed radians and metres, the Euclidean norm is not a physical length unless the coordinates have been scaled on purpose. Prefer this formula in a space where one norm means one thing: workspace metres, or joint space with a stated scaling.

Straight interpolation between two points is

$$
p(s)=(1-s)p_0+s p_1
$$

[eq.robotics.trajectory_lerp], for \(s\) from 0 to 1, in a Euclidean task space. The record is geometric. It does not assign time. A constant \(\dot{s}\) is a choice you add afterward; the formula itself has no clock. On a robot, a straight line in joint space is not a straight line in the room, and a straight line in the room is not a straight line in joint space. Interpolate in the space whose obstacles and process constraints you actually care about, then verify the other space.

Linear interpolation in orientation is not this formula. Rotation matrices are not a Euclidean vector space. A task-space lerp of \((x, y, z)\) can sit next to a separate orientation interpolation. Mixing a rotation matrix into \(p\) and lerping its nine entries breaks orthogonality.

## Sampling: one steer step

Grid search on a fine configuration lattice is honest and expensive. The number of cells grows exponentially with the dimension of \(q\). Sampling-based planners, including probabilistic roadmaps and rapidly exploring random trees (RRTs), build a graph or a tree from random samples instead of storing every cell.

One RRT steer step moves a fixed distance from a nearby node toward a random sample:

$$
q_{\mathrm{new}}=q_{\mathrm{near}}+\epsilon\frac{q_{\mathrm{rand}}-q_{\mathrm{near}}}{\|q_{\mathrm{rand}}-q_{\mathrm{near}}\|}
$$

[eq.robotics.rrt_sample]. The norm in the fraction is the same Euclidean configuration metric the record assumes. \(\epsilon\) is a step length in that metric. The new point is accepted only if the segment from \(q_{\mathrm{near}}\) to \(q_{\mathrm{new}}\) stays in free space and inside joint limits. The formula does not claim the result is short, smooth, or dynamically executable. It claims a point at distance \(\epsilon\) toward the sample.

A path returned by RRT is a feasible polyline in the metric that was sampled. Post-processing — shortcutting, spline fitting, time scaling — is a second stage. Skipping it and sending the tree edges to a servo is a common way to get a jerky, still technically collision-free motion.

## Search families, and what each one returns

Grid search (Dijkstra or A* on a lattice) returns a resolution-optimal path in the graph you built. The optimum is only as good as the cell size. Halving the cell size multiplies memory by \(2^n\) in \(n\) dimensions. A two-joint arm can live on a grid. A seven-joint arm generally cannot.

A probabilistic roadmap builds a graph of free samples once, then answers many queries by search on that graph. It fits a cell whose obstacles are stable for a shift. An RRT grows a tree from the start (or from both ends) and is the usual choice for a one-off query in a changing scene. Both return a feasible polyline. Neither record in this article claims a shortest path. The only sampling formula cataloged here is the steer step.

After a feasible polyline exists, a shortcutting pass deletes vertices when the straight segment between non-adjacent vertices stays free. Length from the polyline formula drops. The result is still geometric. A time-scaling pass then stretches \(s(t)\) until joint speed, acceleration, and the torque model are inside limits. Time scaling that ignores torque will still saturate a wrist when the arm is outstretched.

| Planner output | You may treat it as | You may not treat it as |
|---|---|---|
| Free polyline in \(q\) | A collision-free geometric candidate at the checker resolution | A torque-feasible trajectory |
| Short-cut polyline | A shorter candidate in the same metric | A unique optimum |
| Timed path after scaling | An executable command if the dynamic check passed | Proof the real robot will track it |
| One inverse-kinematics seed | One posture that hits the goal pose | The only posture, or a collision-free one |

## Clearance, uncertainty, and replanning

A path that grazes an obstacle in the nominal model will hit it when the localization error is larger than the gap. Inflate obstacles by a margin that covers map error, control error, and the robot’s body tolerance, then check the true geometry against the inflated set or check a swept body against the raw set. Do one of those consistently. Doing neither and adding a “safety factor” in a slide is not a clearance model.

If obstacles move, the state needs time or the planner needs to run again. A replan that always starts from scratch at human reaction time is often too slow; a tree that can be repaired, or a short-horizon plan in front of a slower global plan, is the usual split. The steer formula is unchanged. The bookkeeping around it is the design.

Typical step sizes are a fraction of the clearance you care about. A 10 mm clearance with a 50 mm steer in task space will accept segments that cut the clearance. In joint space the same \(\epsilon\) means different tool motion at different postures, because \(J\) changes. That is another reason the Jacobian is consulted after the geometric step, not inside the recorded steer.

## The Jacobian is an execution map

A geometric planner does not need joint rates. A timed path does. The local map from joint rates to task-space velocity is

$$
\dot{\mathbf{x}} = J(\mathbf{q})\,\dot{\mathbf{q}}
$$

[eq.robotics.jacobian_velocity], for differentiable serial-chain kinematics. This record is a neighbor of the planner: it does not decide collisions or costs. It converts a desired \(\dot{x}\) into a \(\dot{q}\) when \(J\) has a usable inverse, and it predicts the task velocity a chosen \(\dot{q}\) will produce. Near a singularity that inverse is not usable; the kinematics article treats the rank loss. A planner that only checks positions can still emit a path that passes next to a singularity and then fails at the velocity step.

If the path is a workspace lerp \(p(s)\) and a time law \(s(t)\) is chosen, \(\dot{p} = p'(s)\,\dot{s}\) is the \(\dot{x}\) you ask \(J\) to realize. Joint limits on \(\dot{q}\) then become limits on \(\dot{s}\).

## **Checkable example**

Workspace waypoints in metres: \(p_0 = (0, 0)\), \(p_1 = (3, 0)\), \(p_2 = (3, 4)\). The polyline length is

\[
L = \|(3,0)-(0,0)\| + \|(3,4)-(3,0)\| = 3 + 4 = 7\,\mathrm{m}.
\]

The straight distance from start to end is \(\sqrt{3^2+4^2} = 5\,\mathrm{m}\). Both numbers use [eq.robotics.path_length] in the plane. The extra 2 m is the corner, not a bug.

The lerp at \(s = 0.25\) from \(p_0\) to \(p_2\) is

\[
p(0.25) = 0.75\,(0,0) + 0.25\,(3,4) = (0.75,\ 1.0)\,\mathrm{m},
\]

by [eq.robotics.trajectory_lerp]. That point is not on the polyline. Interpolating the chord cuts across the corner the polyline went around. If the corner exists to avoid an obstacle, the chord is the collision.

RRT steer: \(q_{\mathrm{near}} = (0.20,\ 0.40)\), \(q_{\mathrm{rand}} = (1.20,\ 0.40)\), \(\epsilon = 0.15\), in a joint metric already scaled to be Euclidean. The difference is \((1, 0)\), norm 1, so

\[
q_{\mathrm{new}} = (0.20,\ 0.40) + 0.15\,(1,\ 0) = (0.35,\ 0.40).
\]

The step length is 0.15 in the metric, not 0.15 m in the room, unless that metric was metres. A joint limit \(q_{\max} = (0.30,\ 1.0)\) rejects \(q_{\mathrm{new}}\) because the first coordinate 0.35 exceeds 0.30, by [eq.robotics.joint_limit].

A separate velocity check at a posture where

\[
J = \begin{bmatrix} 0.20 & 0 \\ 0.10 & 0.30 \end{bmatrix}\ \mathrm{m/rad},
\qquad
\dot{q} = \begin{bmatrix} 0.50 \\ -0.20 \end{bmatrix}\ \mathrm{rad/s}
\]

gives \(\dot{x} = (0.10,\ -0.01)\,\mathrm{m/s}\) by the Jacobian record. The map assumed a differentiable serial chain and this numerical \(J\). It is not a collision result.

## When a geometric plan does not execute

- **Moving obstacles.** A free space computed from one map is stale when a person or another axis enters it. Time has to become part of the state, or the robot has to replan.
- **Localization error.** The checker uses an estimated \(q\) and an estimated obstacle pose. A 10 mm map error consumes a 10 mm clearance.
- **Mixed units in the norm.** An RRT step of \(\epsilon = 0.2\) in a vector of metres and radians steers a meaningless ellipse. Scale the coordinates or use a different metric; the recorded steer formula will not do that for you.
- **Singularity on the path.** Positions can be legal while \(J\) drops rank and the timed path asks for a finite \(\dot{x}\) the joints cannot produce.
- **No time law.** A lerp in \(s\) is not a trajectory. Torque and speed limits live in time. See dynamics before sending the path to a drive.
- **Incomplete inverse.** One returned \(q = f^{-1}(x)\) can be in collision while another inverse solution is free. The idea-level inverse record does not enumerate solutions.
- **Checker resolution.** A step longer than a thin panel will report a false free path. Tighten the segment test before blaming the planner.

A practical acceptance test, after the arithmetic, is short: plot the polyline and the body samples, confirm the minimum clearance in the same units as the map, confirm every sample satisfies the joint-limit inequality, and only then attach a time law and a torque check. A path that fails any one of those is not “mostly feasible.”

## Limits and links

Path length is a Euclidean polyline. The lerp is geometric and untimed. The RRT record is one steer step in a Euclidean configuration metric. Joint limits in the recorded inequality are independent box bounds. Forward and inverse kinematics are the pose queries; the inverse record allows several solutions and does not list them. The Jacobian is the velocity map used when a path is executed, not the collision predicate.

Pose and singularities are in [Robot kinematics](topic.html?id=robot-kinematics). Effort along the path is in [Robot dynamics](topic.html?id=robot-dynamics). Where planning sits in the robot stack is in [Robotics overview](topic.html?id=robotics-overview).
