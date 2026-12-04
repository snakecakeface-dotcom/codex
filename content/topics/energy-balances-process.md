---
id: energy-balances-process
title: Process energy balances
domain: Chemical
status: outline
blurb: Structure steady and transient energy accounting for process equipment.
tags:
- balances
- thermo
methodologies:
- conservation-laws
requires:
- mass-balances
- first-law-thermo
equations:
- eq.thermo.steady_energy_balance
- eq.thermo.steady_flow_energy
- eq.thermo.enthalpy_def
- eq.energy.carnot
concepts:
- concept.lumped_ode_balance
citations:
- cite.mechchem-doe-energy
- cite.mechchem-doe-exchangers
---

# Process energy balances

An energy balance is accounting on a defined control volume: streams, heat, work, and accumulation. This article answers how to write the steady open-system balance, when the single-stream form is enough, why enthalpy appears, when kinetic and potential energy are worth the ink, and how a heat of reaction is counted once. The numerical examples use constant heat capacity only where that model is stated. Steam, mixtures, and reacting flows need enthalpies from a table or an equation of state.

Solve the mass balance first. Energy terms are \(\dot{m} h\) products, and an enthalpy assigned to the wrong flow rate does not become correct in the energy equation. Composition and phase fix which enthalpy table you are allowed to open.

## Draw the boundary, then the terms

Sketch the vessel, the exchanger, or the short pipe run, and mark every arrow that crosses the boundary.

- Mass streams, each with a flow rate, a composition, a phase, and enough state variables to fix enthalpy.
- Heat rate \(\dot{Q}\) into the control volume: jackets, electrical heaters, losses from bare metal.
- Shaft work, pumps, compressors, turbines, and agitators. Electrical input to a heater is heat or work depending on where you drew the boundary; pick one treatment and keep it.
- Accumulation of internal energy if the inventory or its temperature is changing.

At steady state the accumulation is zero. A batch that is still heating, a tank that is filling, and a regenerator that is switching are unsteady on purpose. The concept attached to this page is a lumped inventory: one temperature (or one enthalpy) for the holdup, with streams and heat as the exchanges. That lump is fair when the vessel is well mixed or when you only need the inventory-average energy. A packed tube with a front moving through it needs a distributed balance.

Sign convention has to be written next to the equation you chose. Two stored forms below do not use the same placement of the work term.

## Steady multi-stream balance

$$
0=\dot{Q}-\dot{W}_{s}+\sum_{in}\dot{m}(h+V^2/2+gz)-\sum_{out}\dot{m}(h+V^2/2+gz)
$$

[eq.thermo.steady_energy_balance] is the steady control-volume statement. Heat into the volume is positive. Shaft work out of the volume is positive. Every inlet and every outlet stream is in the sums. There is no accumulation term because the operation is steady. Drop kinetic or potential energy only after the magnitudes are compared with the enthalpy changes, as in the section below.

For a heater, a mixer, or a heat exchanger with no shaft and with negligible kinetic and potential changes, the balance collapses to \(\dot{Q} = \sum_{\mathrm{out}}\dot{m} h - \sum_{\mathrm{in}}\dot{m} h\). Heat in equals the gain in enthalpy flow. An insulated mixer has \(\dot{Q} = 0\), so the outlet enthalpy flow equals the sum of the inlet enthalpy flows.

A heat exchanger with two streams and negligible external loss has \(0 = \dot{m}_h (h_{h,\mathrm{in}} - h_{h,\mathrm{out}}) + \dot{m}_c (h_{c,\mathrm{in}} - h_{c,\mathrm{out}})\), which is the statement that the hot stream’s enthalpy drop pays for the cold stream’s enthalpy rise. If those two duties differ by more than the metering uncertainty, the balance is missing a stream, a leak, a reaction, or a heat loss.

## Single-stream form

$$
\dot{Q}-\dot{W}=\dot{m}\big(\Delta h+\tfrac{1}{2}\Delta V^{2}+g\Delta z\big)
$$

[eq.thermo.steady_flow_energy] is the steady single-inlet, single-outlet reduction. \(\Delta\) is outlet minus inlet. The record notes that shaft kinetic energy is left out of this written form; the mechanical energy it carries is whatever you included in \(\dot{W}\). Use the multi-stream equation whenever a second inlet or a second outlet exists. Forcing a mixer into a single \(\Delta h\) hides a stream.

Read the work sign from the equation you are using. In the multi-stream form, \(\dot{W}_s\) is positive when the equipment delivers shaft work. In the single-stream form as written, \(\dot{Q} - \dot{W}\) sits on the left and \(\dot{W}\) is positive when it increases the quantity subtracted from \(\dot{Q}\). A pump problem copied from one textbook into the other equation will flip the temperature rise. Write “work out positive” or “work in positive” on the page.

For a liquid pump or a compressor, \(\dot{Q}\) is often small relative to shaft work if the machine is small and the residence time is short, but intercoolers exist precisely because that assumption fails on a large compression ratio. Measure or estimate the heat loss before setting \(\dot{Q} = 0\).

## Enthalpy, sensible heat, phase change, reaction

$$
H=U+pV
$$

[eq.thermo.enthalpy_def] defines enthalpy as internal energy plus the pressure–volume product, an equilibrium state property. Stream tables use specific enthalpy \(h = u + pv\) because the flow work required to push fluid into the control volume is already inside \(h\). That is why the steady-flow equations transport \(h\) and not \(u\).

With a constant specific heat and no phase change, \(\Delta h \approx c_p \Delta T\), and the reference temperature cancels in a difference. That model is appropriate for liquid water over a modest temperature range, and for ideal-gas sensible changes when \(c_p\) is taken at a stated average temperature. It is the wrong model across a boil, a condensation, or a large pressure change in a real gas. Use steam-table enthalpies for water when the stream is near saturation or is vapor. Latent heat then appears as a jump in \(h\) at essentially constant \(T\), and the energy balance still closes on enthalpy, not on \(c_p \Delta T\).

Reaction heat is the same accounting with formation or combustion enthalpies. Either:

- carry each species enthalpy as \(\Delta h_f^\circ + \) sensible departure, so the heat of reaction appears automatically when composition changes between inlet and outlet, or
- write an explicit \((-\Delta H_r)\times(\mathrm{extent\ rate})\) as a source and use sensible enthalpies only.

Using formation enthalpies and also adding \(\Delta H_r\) counts the reaction twice. Using neither omits it. Pick one basis, including the standard state the enthalpies came from, and use it on every stream.

For an incompressible liquid at fixed temperature, the pressure part of specific enthalpy is on the order of \(\Delta p/\rho\). That follows from \(h = u + p/\rho\) when \(u\) is unchanged. A \(200\ \mathrm{kPa}\) rise in water is about \(200\ \mathrm{J/kg}\), or about \(0.05\ \mathrm{K}\) if it were dumped into \(c_p\). The reversible pump work is that order. The measured temperature rise is often larger because the inefficiency becomes internal energy. A pump energy balance that ignores inefficiency will not match a thermocouple.

## Kinetic and potential energy

Compare \(V^2/2\) and \(gz\) with \(\Delta h\) before dropping them.

| Term | Magnitude | Equivalent water \(\Delta T = (\mathrm{term})/c_p\) | Basis |
|---|---|---|---|
| \(V = 2\ \mathrm{m/s}\) | \(2\ \mathrm{J/kg}\) | \(< 0.001\ \mathrm{K}\) | ordinary process pipe |
| \(V = 30\ \mathrm{m/s}\) | \(450\ \mathrm{J/kg}\) | \(0.11\ \mathrm{K}\) | \(c_p = 4180\ \mathrm{J/(kg\cdot K)}\) |
| \(V = 300\ \mathrm{m/s}\) | \(45\ \mathrm{kJ/kg}\) | \(11\ \mathrm{K}\) | nozzle or steam leak; keep the term |
| \(\Delta z = 10\ \mathrm{m}\) | \(98\ \mathrm{J/kg}\) | \(0.02\ \mathrm{K}\) | \(g = 9.81\ \mathrm{m/s^2}\) |
| \(\Delta z = 200\ \mathrm{m}\) | \(2.0\ \mathrm{kJ/kg}\) | \(0.5\ \mathrm{K}\) | tall column; still small next to boiling |
| Liquid \(\Delta p = 200\ \mathrm{kPa}\) | \(\Delta p/\rho = 200\ \mathrm{J/kg}\) | \(0.05\ \mathrm{K}\) | incompressible estimate above |
| Evaporating water at 1 atm | \(\sim 2250\ \mathrm{kJ/kg}\) | latent, not a \(\Delta T\) | steam-table order |

Process heaters, mixers, and liquid exchangers are enthalpy problems. Nozzles, ejectors, and relief discharges are kinetic-energy problems. A balance that keeps six digits of \(c_p \Delta T\) and drops a 300 m/s jet is spending precision on the wrong term.

## Carnot is a neighbor of this balance

$$
\eta_{\mathrm{C}}=1-\frac{T_{C}}{T_{H}}
$$

[eq.energy.carnot] is a neighbor of the process energy balance. It is the upper bound on the thermal efficiency of a reversible heat engine between two reservoirs at absolute temperatures \(T_H\) and \(T_C\). It does not close a mixer, a heat exchanger, or a pump. Both reservoir temperatures are absolute. A 600 K source and a 300 K sink give \(\eta_{\mathrm{C}} = 1 - 300/600 = 0.50\). An engine claim of 0.45 between those two temperatures sits inside the bound. A claim of 0.70 does not, and no rearrangement of the steady-flow equation will make it legal. Feasibility, lost work, and entropy production are the subject of [Second law of thermodynamics](topic.html?id=second-law-thermo). Cycle bookkeeping that uses this bound is on [Rankine cycle](topic.html?id=rankine-cycle).

## Checkable example

**Insulated liquid mixer.** Two streams of the same liquid, \(\dot{m}_1 = \dot{m}_2 = 2.0\ \mathrm{kg/s}\), \(c_p = 4180\ \mathrm{J/(kg\cdot K)}\) constant, \(T_1 = 20^\circ\mathrm{C}\), \(T_2 = 60^\circ\mathrm{C}\). No shaft work, insulated, no phase change, speeds of a few metres per second, elevations within a few metres. Kinetic and potential contributions are below \(0.1\ \mathrm{K}\) on the table above, so drop them.

[eq.thermo.steady_energy_balance] with \(\dot{Q} = 0\) and \(\dot{W}_s = 0\) says the outlet enthalpy flow equals the sum of the inlet enthalpy flows. Equal capacity rates then give \(T_{\mathrm{out}} = (20+60)/2 = 40^\circ\mathrm{C}\).

The cold stream gains \(2.0\times 4180\times (40-20) = 1.672\times 10^{5}\ \mathrm{W}\). The hot stream loses the same \(167.2\ \mathrm{kW}\). If the two fluids had different specific heats, averaging the temperatures would be the wrong operation: solve \(\dot{m}_1 c_{p1} T_1 + \dot{m}_2 c_{p2} T_2 = (\dot{m}_1+\dot{m}_2) c_{p,\mathrm{out}} T_{\mathrm{out}}\) only when each \(c_p\) is constant on its own stream, and use a full enthalpy sum when they are not.

**Single-stream heater.** Water, \(\dot{m} = 0.50\ \mathrm{kg/s}\), \(c_p = 4180\ \mathrm{J/(kg\cdot K)}\), inlet \(20^\circ\mathrm{C}\), electrical heat into the fluid boundary \(\dot{Q} = 100\ \mathrm{kW}\), no shaft. From the simplified balance, \(\dot{Q} = \dot{m} c_p \Delta T\).

- \(\Delta T = 100000/(0.50\times 4180) = 47.8\ \mathrm{K}\).
- \(T_{\mathrm{out}} = 20 + 47.8 = 67.8^\circ\mathrm{C}\).

That outlet is still liquid at atmospheric pressure, so the constant-\(c_p\) model is plausible. The same \(100\ \mathrm{kW}\) applied to a stream that boils spends part of the duty on latent heat, and \(c_p \Delta T\) through the boil overstates the temperature rise. Use vapor and liquid enthalpies from [Steam tables](topic.html?id=steam-tables) once a phase boundary is crossed.

## Reaction heat on one extent basis

A liquid feed of species A at \(1.0\ \mathrm{mol/s}\) reacts in a steady isothermal vessel with conversion 0.50. The heat of reaction is \(-50\ \mathrm{kJ}\) per mole of A consumed (exothermic), and inlet and outlet are at the same temperature so the sensible \(\Delta h\) of the mixture is neglected by that statement.

- Extent rate of consumption of A: \(0.50\ \mathrm{mol/s}\).
- Heat released by reaction: \(0.50\times 50 = 25\ \mathrm{kW}\).
- To hold the temperature, the jacket removes \(25\ \mathrm{kW}\). In [eq.thermo.steady_energy_balance] that removal is a negative \(\dot{Q}\) if heat-in is positive.

If the same duty is also buried in outlet formation enthalpies, the jacket term must not be added again. If the outlet is hotter than the inlet, add \(\sum \dot{m}\Delta h_{\mathrm{sensible}}\) on top of the \(25\ \mathrm{kW}\). A \(2\ \mathrm{kg/s}\) stream with \(c_p = 2000\ \mathrm{J/(kg\cdot K)}\) and a \(10\ \mathrm{K}\) rise carries \(40\ \mathrm{kW}\), which is larger than the reaction term in this particular example. “Isothermal” is a calculation result, not a label on the vessel.

## Compressor sign check

Air at \(1.0\ \mathrm{kg/s}\) is compressed from a state with specific enthalpy \(h_1\) to \(h_2 = h_1 + 100\ \mathrm{kJ/kg}\). Kinetic and potential changes are negligible and the casing loss is neglected. One inlet, one outlet.

From [eq.thermo.steady_energy_balance] with \(\dot{Q} = 0\): \(0 = -\dot{W}_s + \dot{m}(h_1 - h_2)\), so \(\dot{W}_s = \dot{m}(h_1-h_2) = -100\ \mathrm{kW}\). Negative shaft work out means \(100\ \mathrm{kW}\) enters the control volume through the shaft. The single-stream form [eq.thermo.steady_flow_energy] produces the same magnitude only after its own work sign is aligned with this convention. Write the sign on the calculation, then the temperature ratio or the polytropic path can be whatever the compressor actually does.

## Calculation order

1. Draw the boundary and list streams, \(\dot{Q}\), and shaft work.
2. Close mass and, if needed, element balances. Fix every \(\dot{m}\).
3. Choose the enthalpy basis: sensible \(c_p\), steam table, or formation plus sensible.
4. Estimate \(V^2/2\) and \(gz\). Drop them only if they are small next to \(\Delta h\) on the table above.
5. Write [eq.thermo.steady_energy_balance] or the single-stream form, with the work sign in words.
6. Solve for the one unknown: a temperature, a duty, or a power.
7. If a reaction is present, confirm \(\Delta H\) was counted once.
8. If the result crosses a bubble or dew point, replace \(c_p\Delta T\) with table enthalpies and repeat.
9. For a transient, put the accumulation term back and integrate, or estimate \(Mc\Delta T/\dot{Q}\) only when the assumptions under that estimate are true.

### Unsteady inventory

A heated, well-mixed tank with one inlet and one outlet keeps an accumulation term \(d(Mu)/dt\) or, with constant holdup mass and constant \(c\), \(M c\, dT/dt\). The steady equations on this page are the long-time limit of that statement after the derivative goes to zero. Startup, batch heat-up, and a vessel that is filling need the derivative. A common process estimate of the heat-up time is \(M c \Delta T / \dot{Q}\) when flow terms are absent and \(c\) is constant. A \(500\ \mathrm{kg}\) batch, \(c = 2000\ \mathrm{J/(kg\cdot K)}\), heated by \(20\ \mathrm{kW}\) through \(40\ \mathrm{K}\), needs \(500\times 2000\times 40/20000 = 2000\ \mathrm{s}\), about 33 min, if the heat actually enters the fluid and the properties stay constant. Losses and a temperature-dependent duty stretch that time.

## Failure modes

- Mass balance left open. Energy cannot repair an unknown flow split.
- Formation enthalpies on some streams and sensible enthalpies on others. The difference is a spurious heat of reaction equal to the missing \(\Delta h_f\).
- Reaction heat added once explicitly and once inside the enthalpies.
- Work sign flipped between the multi-stream and single-stream forms.
- \(\dot{Q} = 0\) used on a large uninsulated vessel. Estimate the loss with a surface coefficient and the wall-to-air temperature difference before dropping it. A \(2\ \mathrm{m^2}\) bare surface with \(h = 10\ \mathrm{W/(m^2\cdot K)}\) and a \(80\ \mathrm{K}\) rise loses about \(1.6\ \mathrm{kW}\). That is noise on a \(10\ \mathrm{MW}\) reboiler and the whole story on a pilot still.
- Kinetic energy dropped in a relief or a nozzle calculation, where \(V^2/2\) is the term the balance exists to find.
- Constant \(c_p\) carried through a phase change.
- Steady equations used during fill or heat-up, then compared with a transient thermocouple.
- Pressure contribution ignored on a gas compressor, where \(\Delta h\) is the compressor work and is not \(c_p \Delta T\) alone unless the path is specified. An isenthalpic valve is the opposite case: \(h\) is constant and temperature can still change (Joule–Thomson).

## Limits and links

State the boundary, the sign convention, the enthalpy basis, and which terms were dropped after a magnitude check. Mass flow and composition come from [Mass balances](topic.html?id=mass-balances). The physical statement this page specializes to open systems is the [First law](topic.html?id=first-law-thermo). Real-water properties are [Steam tables](topic.html?id=steam-tables). Exchanger duties that must match on both streams are [Heat exchangers — LMTD](topic.html?id=heat-exchangers-lmtd) and [Effectiveness–NTU method](topic.html?id=effectiveness-ntu). Shaft-work bounds and lost work are [Second law of thermodynamics](topic.html?id=second-law-thermo). Ideal-gas sensible changes use [Ideal gas](topic.html?id=ideal-gas).
