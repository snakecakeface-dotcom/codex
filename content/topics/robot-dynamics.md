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

Robot dynamics relates applied forces and torques to motion. For a manipulator, the required joint effort depends on the robot’s configuration, velocity, acceleration, link inertias, gravity, and interaction with the environment. This is different from [kinematics](topic.html?id=robot-kinematics), which describes motion without asking what forces produce it.

## Joint-space model

The standard joint-space model is cataloged as `eq.robotics.manipulator_dynamics`. Its inertia term couples joint accelerations; velocity-dependent terms account for Coriolis and centrifugal effects; gravity contributes configuration-dependent loads; and external contact loads can map through the Jacobian. The relation is a model structure, not a universal numeric answer: its matrices and vectors depend on link geometry, mass distribution, joint conventions, and frame definitions. Newton’s second law `eq.mech.newtons_second` and kinetic energy `eq.mech.kinetic_energy` are useful foundations for building and checking it.

Consider a vertical one-joint arm holding a payload. Even at rest, its motor must provide effort against gravity; the holding demand changes as the arm moves the payload relative to its pivot. During acceleration, inertia adds a further demand, while friction and transmission losses create additional real-world requirements not represented by an ideal rigid-link model. A gravity-compensation command can reduce the effort needed for slow motion, but it does not remove acceleration or external-load requirements.

## Modeling and use

One derivation route uses energy and generalized coordinates; another applies force and torque balances link by link. Both require consistent coordinate frames, masses, inertias, and sign conventions. The kinematic Jacobian connects joint rates to end-effector motion and maps external wrenches back to generalized joint loads. Modern Robotics develops these dynamics foundations (`cite.robotics-modern-robotics-dynamics`).

Dynamics supports actuator sizing, simulation, feedforward control, and interaction analysis. Check units, static equilibrium cases, and limiting configurations against simpler calculations. Incorrect inertial parameters or an omitted payload can make the predicted effort substantially wrong.

## Limits

Rigid-body models omit structural flexibility, backlash, friction detail, electrical actuator dynamics, and contact compliance unless these are added. Parameter identification and sensor quality also constrain accuracy. Do not treat a nominal model as proof of safe force or torque limits; validate the assembled robot and its loads. Continue to [motion planning](topic.html?id=motion-planning-intro) to see how dynamics constrains executable motion.
