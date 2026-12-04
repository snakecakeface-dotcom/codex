---
id: robotics-overview
title: Robotics overview
domain: Robotics
status: outline
blurb: Robotics combines physical platforms, sensing, estimation, planning, control,
  and task execution.
tags:
- robotics
- overview
methodologies:
- feedback-control
- linear-algebra-methods
requires:
- linear-algebra
- control-systems-overview
concepts:
- concept.feedback_loop
citations:
- cite.robotics-modern-robotics
- cite.robotics-motion-planning
equations:
- eq.robotics.jacobian_velocity
- eq.robotics.forward_kinematics
- eq.robotics.manipulator_dynamics
- eq.robotics.workspace_volume_proxy
- eq.robotics.trajectory_lerp
---

# Robotics overview

Robotics is the engineering of machines that sense a physical scene and act in it. This article answers how the pieces fit: platform, kinematics, dynamics, planning, feedback, and the interfaces where those pieces disagree. It does not size an actuator or prove a path. Those calculations live in the linked articles, using the equations named here only as the maps that connect them.

A robot may be a fixed manipulator, a mobile base, or both. Behavior is the closed interaction of structure, actuators, sensors, computation, and the environment. A better controller on a wrong kinematic zero, or a correct kinematic model with a blind sensor, does not become a working cell.

## Sense, decide, act

The loop is the same shape as any feedback system, with a heavier plant model. The robot measures, estimates the state that matters, chooses an action, and applies a command. Feedback compares what happened with what was asked. Sensors add noise and delay, models omit friction and flex, networks drop packets, and actuators saturate. A design that assumes exact pose and exact torque has not started.

A mobile robot driving to a waypoint has to estimate its pose, keep an obstacle representation, plan a free route, turn the route into bounded wheel or joint commands, and correct tracking error. A manipulator adds the joint-to-tool map and, when it touches a part, a contact wrench. The feedback concept is the same one used in [Control systems overview](topic.html?id=control-systems-overview): an error drives a command. The robot-specific content is what the error is expressed in.

| Block | Question it answers | Record used here | Where the detail is |
|---|---|---|---|
| Forward kinematics | Where is the tool at this \(q\)? | \(x = f(q)\) | [Robot kinematics](topic.html?id=robot-kinematics) |
| Velocity map | What joint rates produce this tool velocity? | \(\dot{x} = J(q)\dot{q}\) | Kinematics, and execution of a plan |
| Dynamics | What torque does this motion cost? | Joint-space rigid-body equation | [Robot dynamics](topic.html?id=robot-dynamics) |
| Geometric path | What points does the motion pass through? | Lerp between waypoints | [Motion planning intro](topic.html?id=motion-planning-intro) |
| Feedback | How is tracking error turned into a command? | Loop maps in the controls articles | [PID control](topic.html?id=pid-control) |

The table is an interface list. If two blocks disagree about frame, units, or sample time, the stack fails at the interface even when each block’s own equation is implemented correctly.

## The three maps, stated once

Forward kinematics,

$$
x=f(q)
$$

[eq.robotics.forward_kinematics], assumes a known kinematic model. It is the pose the rest of the stack is allowed to believe. A tool offset that is missing from \(f\) shifts every visual servo and every planned grasp by that offset.

Joint rates and tool velocity meet at

$$
\dot{\mathbf{x}} = J(\mathbf{q})\,\dot{\mathbf{q}}
$$

[eq.robotics.jacobian_velocity], for a differentiable serial chain. This is the linear map a resolved-rate controller and a timed Cartesian path both need. It is a neighbor of planning proper: a collision checker can run on \(f(q)\) alone. The Jacobian becomes mandatory when the path has a clock. Rank loss of \(J\) is a kinematics fact with a dynamics consequence, because the torque solution will ask for rates the drives cannot supply.

Rigid-body effort is

$$
M(q)\ddot{q} + C(q,\dot{q})\dot{q} + g(q) = \tau + J(q)^T F_{\mathrm{ext}}
$$

[eq.robotics.manipulator_dynamics]. Assumptions: rigid links, ideal joints, and coordinates consistent with \(J\) and \(f\). Gravity holding torque, acceleration torque, and contact torque are three different columns of the same balance. A controller that cancels \(g(q)\) and ignores \(M\ddot{q}\) will track a slow lerp and miss a fast one. Parameter error in \(M\) shows up as tracking lag, not as a kinematics residual.

A straight geometric blend between two task points is

$$
p(s)=(1-s)p_0+s p_1
$$

[eq.robotics.trajectory_lerp], in a Euclidean task space. The record has no time. Calling the result a trajectory before \(s(t)\) is chosen overstates what the formula does. Joint-space interpolation and task-space interpolation produce different tool paths; pick the one the process cares about and collision-check the other.

## Workspace grows with the cube of size, as a proxy

For geometrically similar manipulators the reachable-envelope volume scales as

$$
V_{\mathrm{ws}}\propto L^{3}
$$

[eq.robotics.workspace_volume_proxy], where \(L\) is a characteristic link length. The assumption is geometric similarity: the same joint-limit pattern, scaled. Doubling every length multiplies the envelope volume by eight and does not multiply payload, stiffness, or accuracy by eight. A longer arm is usually less stiff, and the absolute tool error from a given angular error grows with \(L\). The proportionality is a sizing sketch. It is not a measured workspace and it is not a sphere of radius \(L\); joint limits remove most of that sphere.

Mobile robots do not use this proxy. Their workspace is the map, limited by obstacles and by localization, not by a link length.

## Frames, clocks, and numbers worth memorizing as bands

Every interface in the table needs a frame name and a unit. Base, flange, tool, and camera frames that differ by an unrecorded transform will pass a unit test on joint motion and fail on a grasp. Time has the same status. A planner at 10 Hz and a servo at 1 kHz are compatible only with an explicit hold or interpolation rule between planner ticks.

| Quantity | Order of magnitude | Basis |
|---|---|---|
| Industrial joint servo update | about 0.5–8 kHz | Drive practice; the outer position loop is often slower than the current loop |
| Cartesian planner update | about 10–200 Hz | Motion controllers; slower than the joint servo |
| Small-arm repeatability | hundredths of a millimetre to a few tenths | Vendor repeatability, unloaded; accuracy is a larger number |
| Warehouse mobile-robot speed | about 0.5–1.5 m/s | Deployed indoor AMR practice, site-dependent |
| Collaborative tool speed | often a few hundred mm/s | Risk-assessment outcome, not a universal cap |
| Similar-arm volume ratio | \(8\times\) when length doubles | [eq.robotics.workspace_volume_proxy] |

Repeatability is the scatter when the arm returns to the same joint target. Accuracy is the error versus an external metrology frame. Quoting repeatability as if it were accuracy is the usual overclaim. Collaborative speed is whatever the risk assessment allows for that force and that contact area; the table only blocks the idea that “robot speed” is a single catalog number.

## Platforms and what changes in the model

A serial arm has a fixed base, a joint vector \(q\), and a tool frame. A differential-drive base has a pose on the floor and a nonholonomic constraint: it does not sideslip on command. A mobile manipulator is both, and the configuration is the concatenation. The forward map \(x = f(q)\) still applies, with a larger \(q\). The workspace-volume proxy does not: the mobile base’s reachable set is the navigable floor, not \(L^3\).

Parallel mechanisms (a hexapod, a delta) use the same feedback idea and a different \(f\). Their Jacobian relates actuator rates to the moving plate and is often square and stiff in a small workspace. Do not reuse a serial-arm reach number for a platform whose travel is set by leg interference.

| Platform | Configuration that must be planned | Failure that looks like “a bad tune” |
|---|---|---|
| Serial arm | Joint angles, within independent or coupled limits | Tool offset wrong by a few millimetres |
| Differential drive | Planar pose plus wheel rolling | Commanded side-step the wheels cannot produce |
| Mobile manipulator | Base pose and arm joints together | Arm plan that assumes a perfectly parked base |
| Parallel platform | Actuator lengths or strut angles | Stroke limit hit inside a “small” move |

Sensing sits in front of all four. Joint encoders measure \(q\) relative to a home position. A camera measures the part in its own frame. Estimation is the step that puts those numbers into the frame \(f\) uses. Skip the estimate and the controller tracks the wrong error with a perfectly respectable PID.

## What the stack owes the safety case

These equations do not limit speed, force, or stopping distance. A safety case adds monitored limits, a defined stop category, and a reaction to the loss of the sensor the loop depends on. Collaborative applications set those limits from contact force and body region, which is why the speed band in the table is an order of magnitude rather than a code citation. A correct rigid-body \(\tau\) tells you whether the drive can make the move. It does not tell you whether a person may stand inside the envelope while the move runs.

Startup, teach mode, and a dropped fieldbus are separate operating modes. Gains and plans that are valid in automatic mode are not automatically valid with a person holding a pendant. Write the mode into the interface list next to the frame and the clock.

## A waypoint, end to end

Consider a wheeled base asked to move 4 m forward and stop within 50 mm, with a person-scale obstacle 1 m to the side of the straight line.

1. Estimation supplies a pose in the map frame. If that pose is 100 mm wrong, the 50 mm stop tolerance is already gone.
2. Planning searches a free path. A lerp from start to goal is the straight command [eq.robotics.trajectory_lerp]. It is feasible only if the corridor is clear. The side obstacle does not intersect that particular segment; a wider vehicle body might. The checker has to use the body, via the configuration, not the midpoint of the axle alone.
3. A time law turns \(s\) into a speed on the order of 1 m/s from the table, so the move lasts a few seconds plus accel ramps. The lerp formula does not supply the ramps.
4. Feedback tracks the timed path. Wheel slip is a disturbance. The kinematic model \(x = f(q)\) for a differential drive assumes rolling without slip; violation of that assumption is a dynamics and sensing problem, not a bug in \(f\).
5. Stop condition: estimated error under 50 mm for a stated dwell, not a single noisy sample.

A manipulator placing a part uses the same five beats with \(f(q)\), \(J\), and the rigid-body torque balance in the loop. Contact at the end adds \(F_{\mathrm{ext}}\). Ignoring contact and commanding a position into a rigid fixture is how robots bend tools.

## When the decomposition fails

- **Inconsistent frames.** Kinematics in the flange frame and a camera pose in an unnamed frame do not compose. Write the transform or do not claim a grasp point.
- **Similarity proxy used as a volume.** \(V \propto L^3\) compares similar arms. It does not compute the workspace of an arm with a different joint layout.
- **Lerp used as a trajectory.** Without \(s(t)\), dynamics has nothing to evaluate. \(M\ddot{q}\) needs the second derivative.
- **Rigid dynamics on a flexible arm.** The manipulator record assumes rigid links. A long carbon arm at high speed will show a mode the torque equation never saw.
- **Map frozen while the world moves.** Planning’s free space is a snapshot. Warehouse practice replans or stops; a single offline polyline does not.
- **Servo bandwidth ignored.** A path whose curvature changes faster than the position loop can track will be followed as a rounded, late curve. That is a controls limit, visible from [Control systems overview](topic.html?id=control-systems-overview), not a kinematics error.
- **Safety treated as an add-on.** A correct \(f(q)\) is not a safe robot. Speed limits, monitored stops, and a defined reaction to sensor loss sit outside these five equations.

## **Checkable example**

Two geometrically similar arms have characteristic lengths \(L = 0.40\,\mathrm{m}\) and \(L = 0.80\,\mathrm{m}\). The workspace-volume proxy gives

\[
\frac{V(0.80)}{V(0.40)} = \left(\frac{0.80}{0.40}\right)^3 = 8.
\]

The factor 8 is [eq.robotics.workspace_volume_proxy] under geometric similarity. It is not a claim that either envelope equals \(\tfrac{4}{3}\pi L^3\). If the smaller arm’s reachable volume were measured at \(0.15\,\mathrm{m^3}\), the proxy estimates \(1.2\,\mathrm{m^3}\) for the larger one, and a joint-limit difference of a few tenths of a radian is enough to move that estimate by a large fraction. Use it to reject a layout that is an order of magnitude too small, then compute the real envelope from \(f(q)\) over the joint box.

A separate geometric check: lerp from \(p_0 = (0, 0, 0.2)\,\mathrm{m}\) to \(p_1 = (0.6, 0.8, 0.2)\,\mathrm{m}\) at \(s = 0.5\) gives

\[
p(0.5) = (0.3,\ 0.4,\ 0.2)\,\mathrm{m}
\]

by [eq.robotics.trajectory_lerp]. The segment length is \(\sqrt{0.6^2+0.8^2} = 1.0\,\mathrm{m}\) at constant height. At a planned \(0.5\,\mathrm{m/s}\) along the path, the motion lasts 2.0 s plus whatever accel time the drive adds. Those 2.0 s are not in the lerp record; they come from choosing a speed. If this segment is a joint-space lerp instead, the tool will not follow that straight metre, and the duration estimate does not apply to the tool path.

Forward kinematics and the Jacobian are not needed to arithmetic-check the lerp. They are needed before the 0.5 m/s tool speed is turned into joint commands. Dynamics is needed before that speed is declared executable: a vertical lift of a payload whose gravity torque exceeds the drive is a different segment, even if \(f(q)\) says the poses exist.

## What to hold constant when you compare two robots

Compare arms at the same payload, the same reach posture, and the same duty cycle. A payload quoted at the wrist flange is not the payload at full extension. A reach quoted as a single radius ignores the hole near the base that the arm cannot fold into. The volume proxy is useful exactly when those geometric ratios match and misleading when one arm is a long SCARA and the other is a spherical wrist on a rotary base.

Compare controllers at the same sample rate and the same sensor suite. A 1 kHz servo with an encoder and a 50 Hz visual servo are different loops that can sit on the same mechanism. The overview equations do not become false; the bandwidth assumption you used when you turned a lerp into joint rates does.

Record the frame graph, the unit system, the joint-limit table, and the mass properties next to any claim that \(f\), \(J\), or the rigid-body balance “matched the test.” Without those, a second engineer cannot tell a model error from a setup error.

## Limits and links

The five records in this article are the pose map, the velocity map, the rigid joint-space dynamics, a similarity scaling for workspace volume, and an untimed straight interpolation. Each carries the assumptions printed on the record. None of them is a safety case, a perception algorithm, or a tuned controller.

Continue with [Robot kinematics](topic.html?id=robot-kinematics), [Robot dynamics](topic.html?id=robot-dynamics), and [Motion planning intro](topic.html?id=motion-planning-intro). Feedback as a discipline is [Control systems overview](topic.html?id=control-systems-overview). Sensing hardware is [Sensors and actuators](topic.html?id=sensors-actuators). The linear algebra under frames and Jacobians is [Linear algebra](topic.html?id=linear-algebra).
