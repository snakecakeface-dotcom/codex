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

# Motion planning

Motion planning asks how a robot can move from a start state to a goal while respecting obstacles and constraints. The planning state is often configuration: the set of coordinates that uniquely specify the robot’s pose, such as joint angles for a manipulator or position and heading for a mobile base. This representation lets collision checking consider the entire robot, not just its endpoint. See [robot kinematics](topic.html?id=robot-kinematics) for mapping configuration to physical pose.

## Configuration space and feasibility

Each configuration corresponds to a placement of all robot links. Configurations that cause any link to intersect an obstacle are forbidden; the remaining free configuration space contains candidate paths. Obstacles in workspace therefore induce sometimes complicated regions in configuration space. Joint limits, velocity limits, and task constraints further shrink the feasible set.

For a planar two-link arm, a goal location may be reachable in two different elbow configurations. A straight-line end-effector path can still force a link through an obstacle, so checking only the endpoint trajectory is insufficient. A collision checker must test the robot geometry along the path, with a resolution fine enough to avoid stepping over narrow obstacles. Northwestern’s Modern Robotics materials introduce collision-free paths in configuration space (`cite.robotics-motion-planning`).

## Planning approaches

Grid search can be effective in a small discretized state space, but its memory and resolution costs grow quickly. Sampling-based methods such as probabilistic roadmaps and rapidly exploring random trees search high-dimensional spaces by building connectivity from sampled configurations. They can find useful feasible paths without explicitly constructing every obstacle boundary, but a returned path is not necessarily shortest, smooth, or dynamically executable. A separate optimization or trajectory-generation stage may be needed.

Check a planner by visualizing the path, testing collision clearance, verifying joint and task constraints, and measuring path quality under the application’s cost. For moving obstacles, the planning state may need time as well as configuration. Modern Robotics provides a broader overview of planning strategies and their role in robot motion (`cite.robotics-modern-robotics`).

## Limits

Geometric feasibility is not a guarantee of safe execution. Real robots have finite torque, speed, sensing accuracy, latency, and tracking error. A planner based on a simplified static map may fail when obstacles move or localization drifts. Connect a planned path to [robot dynamics](topic.html?id=robot-dynamics) and control, then validate it in simulation and on hardware under appropriate safety controls.

