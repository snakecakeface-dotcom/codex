---
id: robot-kinematics
title: Robot kinematics
domain: Robotics
status: outline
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

Kinematics describes robot motion geometrically, without requiring a model of the forces that cause it. Forward kinematics maps joint coordinates to link and end-effector poses. Inverse kinematics asks which joint coordinates achieve a desired pose or task. Rigid-body poses are composed using the homogeneous-transform record `eq.robotics.homogeneous_transform`; this provides a consistent way to represent both rotation and translation.

## Forward and inverse problems

For a serial arm, each joint contributes a transformation from one link frame to the next. Multiplying those transforms in their defined order gives the end-effector pose relative to the base. Frame labels matter: reversing a transform or mixing coordinate conventions can produce a plausible but incorrect result. The Modern Robotics foundations present configuration and rigid-body motion in this framework (`cite.robotics-modern-robotics`).

Inverse kinematics is generally harder. A target may have no solution because it lies outside the workspace, one solution, or multiple solutions because different joint configurations place the tool at the same location. Joint limits, self-collision, singularities, and preferred posture further constrain which solution is useful. A numerical solver may converge to one local solution or fail from a poor initial guess; convergence does not prove that all solutions have been found.

## Checkable planar example

For a two-link planar arm with equal link lengths, a target at the fully extended reach can only be reached when the links line up; a nearby target inside the reachable disk can often be reached with either an “elbow-up” or “elbow-down” posture. This simple geometry shows why a Cartesian goal does not uniquely specify joint angles. A useful check is to substitute a candidate joint configuration into forward kinematics and verify that the resulting end-effector pose matches the goal within a stated tolerance.

## Jacobians and limitations

The Jacobian gives a local relationship between small changes in joint coordinates and end-effector motion. Near a singular configuration, some end-effector directions require very large joint rates or cannot be produced instantaneously. Kinematic models also assume known geometry and ideal joints; compliance, backlash, calibration error, and tool offsets cause discrepancies on hardware.

This introduction does not prescribe a single frame convention or inverse-kinematics algorithm. Document both explicitly, test transforms on simple poses, and check limits and collisions before execution. [Robot dynamics](topic.html?id=robot-dynamics) adds forces and actuator effort; [motion planning](topic.html?id=motion-planning-intro) connects configurations along feasible paths.

