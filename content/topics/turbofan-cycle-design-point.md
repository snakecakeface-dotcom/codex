---
id: turbofan-cycle-design-point
title: Conceptual turbofan cycle and design point
domain: Aerospace
status: outline
blurb: Trace a separate-flow turbofan cycle and define the operating point and cycle inputs for first-pass sizing.
tags:
- turbofan
- gas-turbine
- engine-cycle
- design-point
methodologies:
- thermodynamic-cycles
- conservation-laws
- property-models
- dimensional-analysis
- optimization-simulation
- systems-engineering
requires:
- propulsion-intro
- compressible-flow-intro
- first-law-thermo
- ideal-gas
equations:
- eq.aerospace.turbofan_bypass_ratio
- eq.aerospace.turbofan_pressure_ratios
- eq.aerospace.turbofan_net_thrust
- eq.aerospace.turbofan_specific_thrust
- eq.aerospace.turbofan_tsfc
- eq.thermo.steady_energy_balance
- eq.thermo.ideal_gas
citations:
- cite.aerospace-nasa-turbofan
- cite.aerospace-nasa-turbofan-thrust
- cite.aerospace-nasa-turbofan-cycle-analysis
- cite.aerospace-nasa-tsfc
---

# Conceptual turbofan cycle and design point

A turbofan produces thrust from two coupled streams: a hot core stream that supplies shaft power and a cooler bypass stream accelerated by the fan. The fan, core compressor, combustor, turbines, and nozzles must be analyzed together; a component-level pressure ratio or temperature is meaningful only with its station and operating condition specified. This topic develops a steady, separate-exhaust conceptual cycle, not a build-ready engine design. NASA Glenn's overview describes the core/bypass flow split and two-spool arrangement (`cite.aerospace-nasa-turbofan`).

## Flow path and cycle states

The inlet slows and conditions captured air. At station 2 (fan face), total pressure and temperature describe the incoming state. The fan raises total pressure and divides the air into core and bypass flow; the bypass ratio is defined by `eq.aerospace.turbofan_bypass_ratio`. Station 13 denotes fan exit in this topic. The bypass stream continues through its duct and nozzle. Core air passes through additional compression to station 3, where the compressor discharge enters the combustor.

The bypass ratio is the ratio of bypass air to core air at this point:

$$
\alpha = \frac{\dot{m}_{b}}{\dot{m}_{c}}
$$

Combustion adds fuel energy and raises core total temperature while introducing a pressure loss. Station 4 denotes combustor exit and turbine inlet. The high-pressure turbine extracts work to drive the core compressor; the low-pressure turbine drives the fan and any low-pressure compressor. Those shaft balances follow from `eq.thermo.steady_energy_balance`, with mechanical losses and power extraction included in a real cycle model. The hot core stream then expands through its turbine stages and core nozzle. The bypass stream expands through a separate nozzle; mixed-flow engines require a different exit-stream model.

Pressure ratios must state their measurement stations. In this convention, `eq.aerospace.turbofan_pressure_ratios` defines fan total-pressure ratio from station 2 to 13 and overall core-path ratio from station 2 to 3. The latter includes fan and core compression; it is not the core-compressor-only ratio. Station numbering is common practice, not universal, so a calculation should always include a station diagram and consistent total-state definitions.

In the stated station convention, the design ratios are:

$$
\pi_f = \frac{p_{t,13}}{p_{t,2}}, \qquad \pi_{c,\mathrm{overall}} = \frac{p_{t,3}}{p_{t,2}}
$$

## Define a design point before calculating

A design point is one specified flight condition and rating, not a single property of the engine. Start with a mission-driven requirement: flight Mach number, altitude or ambient pressure and temperature, required net thrust, and whether the point is cruise, takeoff, or another rating. Then state the architecture (for example, two-spool, separate exhaust), inlet recovery, bypass ratio, fan and overall pressure ratios, turbine-inlet total temperature, and assumed component efficiencies and pressure losses. NASA's on-design cycle study uses flight Mach number, fan and compressor pressure ratios, bypass ratio, and turbine-inlet temperature as inputs, then calculates performance measures including specific thrust and thrust-specific fuel consumption (`cite.aerospace-nasa-turbofan-cycle-analysis`).

A first-pass steady cycle marches total pressure and temperature through the inlet, fan, core compressor, combustor, turbines, and nozzles. Use `eq.thermo.ideal_gas` only within its property-model limits; high-temperature combustion products generally require suitable gas-property data rather than a constant-property air approximation. Match turbine work to compressor and fan demand on each spool, account for combustor heat addition and pressure loss, then use nozzle expansion to estimate each exit state. Iterate the cycle inputs until the specified thrust and fuel-use targets are compatible with the chosen operating point and assumptions.

## Thrust and fuel-use checks

For separate core and bypass nozzles, the net momentum and pressure balance is `eq.aerospace.turbofan_net_thrust`. It subtracts inlet-air momentum (ram drag) and retains exit-pressure corrections; it is not the rocket-thrust relation. If both nozzles are ideally expanded to ambient pressure, their pressure terms vanish, but the momentum terms remain. NASA Glenn derives the separate-stream thrust and defines bypass ratio from bypass and core air flows (`cite.aerospace-nasa-turbofan-thrust`).

For the separate-flow case, the net thrust balance is:

$$
\begin{aligned}
F_N &= \dot{m}_{9} V_{9} + \dot{m}_{19} V_{19} - (\dot{m}_{c} + \dot{m}_{b}) V_0 \\
&\quad + (p_9-p_0)A_9 + (p_{19}-p_0)A_{19}
\end{aligned}
$$

`eq.aerospace.turbofan_specific_thrust` divides net thrust by total inlet-air flow. It gives a first-pass mass-flow scale for a thrust target, but does not establish inlet capture, fan diameter, or installed thrust. `eq.aerospace.turbofan_tsfc` divides fuel mass flow by net thrust; compare TSFC only at the same flight condition, rating, and thrust convention because fuel consumption changes with speed and altitude (`cite.aerospace-nasa-tsfc`).

Specific thrust and thrust-specific fuel consumption are:

$$
F_s = \frac{F_N}{\dot{m}_0}
$$

$$
\mathrm{TSFC} = \frac{\dot{m}_{f}}{F_N}
$$

## What this model does not size

A cycle deck is a thermodynamic matching model, not detailed hardware design. It does not supply compressor or turbine maps, stage aerodynamics, blade stresses, rotordynamics, cooling design, combustor pattern factor, acoustics, emissions compliance, controls, transient response, or certification evidence. In particular, a single design point cannot prove surge margin or acceptable operation away from that point. Use validated component maps and structural, thermal, controls, and safety analyses before advancing toward an engine design. Continue to [propulsion fundamentals](topic.html?id=propulsion-intro) for propulsion architectures and [aircraft performance](topic.html?id=aircraft-performance) for matching engine capability to vehicle requirements.
