---
id: chemical-kinetics-intro
title: Chemical kinetics intro
domain: Chemical
status: outline
blurb: Rate laws, activation energy, and characteristic reaction times.
tags:
- kinetics
- reaction
methodologies:
- property-models
- transport-phenomena
requires:
- reactors-intro
- ideal-gas
equations:
- eq.chem.arrhenius
- eq.chem.damkohler
- eq.chem.rate_law_power
- eq.chem.equilibrium_const
- eq.chem.thiele_modulus
- eq.chem.effectiveness_factor
- eq.chem.residence_time_pfr
---

# Chemical kinetics intro

A rate law is the relation you use when composition and temperature change how fast a reaction proceeds. This article answers five sizing questions: how a power-law rate is written and what its orders mean, how activation energy moves the rate constant, how residence time compares with reaction time, what a concentration equilibrium constant limits, and when a catalyst pellet is internally diffusion-limited. Reactor volume is the next step, after the rate at the conditions inside the vessel is known.

The equations below are constitutive and scaling relations. They do not replace a measured rate, a heat balance, or a stoichiometric atom balance.

## Power-law rates

In a power-law regime with a defined concentration basis,

$$
r=k C_A^{\alpha}C_B^{\beta}
$$

[eq.chem.rate_law_power] gives \(r\) in mol/(m³·s) when \(C_A\) and \(C_B\) are in mol/m³. The orders \(\alpha\) and \(\beta\) are the exponents in that fit. They equal the stoichiometric coefficients when the step is elementary and follows mass action in the same concentration variables. A fitted order of 1.4 can be the right description inside the window of the data.

The constant \(k\) carries the units that make the product consistent. A first-order rate has \(k\) in s⁻¹. A rate second order in \(C_A\) alone has \(k\) in m³/(mol·s). A value of \(k\) quoted without orders, units, and the concentration basis is an incomplete specification. Mol/L and mol/m³ differ by 1000, and that factor is raised to a power.

Two sign conventions appear in design work. The power-law record writes \(r\) as a positive reaction rate. Reactor mole balances later use \(r_A\), the molar rate of production of species A per volume, which is negative for a reactant. The quantity in the volume equations is then \(-r_A\). State the convention before substituting a number.

### What a measured rate actually is

A constant-volume batch history gives an average rate \(-\Delta C_A/\Delta t\) on a short interval where the rate is nearly constant. A differential reactor holds conversion small so the rate is reported at one composition. An integral reactor reports conversion from inlet to outlet, and the rate law is whatever function integrates to that conversion. Fitting one \((k,\alpha,\beta)\) across all three is a claim that the power-law regime in [eq.chem.rate_law_power] covers those compositions.

Initial-rate plots (log rate versus log concentration at fixed temperature) estimate orders. Curvature on that plot means a single power is the wrong constitutive form: product inhibition, a Langmuir–Hinshelwood denominator, or a shift from kinetic control to mass transfer.

## Temperature: Arrhenius

$$
k=A e^{-E_a/(RT)}
$$

[eq.chem.arrhenius] is an elementary single-barrier model. \(T\) is absolute temperature. \(E_a\) is in J/mol when \(R\) is in J/(mol·K), and \(A\) has the same units as \(k\). Use \(R = 8.314\ \mathrm{J/(mol\cdot K)}\) with \(E_a\) in J/mol. Mixing kJ in the exponent with \(R\) in J is a factor-of-1000 error in \(E_a/(RT)\) and an absurd rate constant.

The sensitivity sits in the exponent. For \(E_a = 50\ \mathrm{kJ/mol}\), raising \(T\) from 300 K to 310 K multiplies \(k\) by about 1.9. Raising it from 300 K to 330 K multiplies \(k\) by about 6.2. That is the basis for the shop rule that a reaction with this activation energy roughly doubles for a 10 K rise near room temperature. The same \(E_a\) at 600 K multiplies \(k\) by only about 1.2 for a 10 K rise, because \(E_a/(RT)\) changes less when \(T\) is already large.

| \(E_a\) | \(k(310\ \mathrm{K})/k(300\ \mathrm{K})\) | Where this magnitude shows up |
|---|---|---|
| 30 kJ/mol | ~1.5 | low-barrier or diffusion-influenced steps |
| 50 kJ/mol | ~1.9 | many homogeneous organic reactions |
| 80 kJ/mol | ~2.8 | higher-barrier liquid or catalytic steps |
| 200 kJ/mol | ~13 | some uncatalyzed gas-phase bond breaking |

The ratios are [eq.chem.arrhenius] with \(R = 8.314\ \mathrm{J/(mol\cdot K)}\). They are scaling checks, not measured rates for a named chemistry.

\(A\) and \(E_a\) are correlated when both are fitted on a short temperature window. A 50 K extrapolation can move \(k\) by a factor of several even when \(\ln k\) versus \(1/T\) looked straight. Report the temperature range of the fit next to the parameters. If the plot bends, a single barrier is the wrong model: a change of mechanism, a catalyst phase change, or internal diffusion (apparent \(E_a\) falls toward half the intrinsic value when a first-order pellet is strongly diffusion-limited).

## Damköhler number and space time

$$
\mathrm{Da}=\frac{\tau}{\tau_{\mathrm{rxn}}}
$$

[eq.chem.damkohler] is residence time divided by a reaction time. The recorded assumption is that the two times are chosen consistently. For a first-order rate, \(\tau_{\mathrm{rxn}} = 1/k\). For \(r = k C_A^{2}\), a consistent scale is \(\tau_{\mathrm{rxn}} = 1/(k C_{A,\mathrm{ref}})\) with an explicit reference concentration, usually the inlet. A Damköhler number built on the inlet concentration changes meaning as the fluid reacts, because the instantaneous rate depends on the local concentration.

$$
\tau=\frac{V}{v_0}
$$

[eq.chem.residence_time_pfr] defines space time as reactor volume over inlet volumetric flow, on a constant-density inlet basis. Use that \(\tau\) in the Damköhler number when the vessel is full and the inlet density is the density used to convert mass flow into \(v_0\). If a gas changes temperature, pressure, or molar count, space time and the mean residence time of a tracer separate. Name which clock the Damköhler number uses.

| Da | Engineering reading | Basis |
|---|---|---|
| much less than 1 | little conversion in one pass if the rate stays near the reference rate | \(\tau\) much shorter than \(\tau_{\mathrm{rxn}}\) |
| order 1 | conversion responds to both volume and \(k\) | the two times are comparable |
| much greater than 1 | the reference reaction is fast relative to the time available | \(\tau\) much longer than \(\tau_{\mathrm{rxn}}\) |

A large Damköhler number still leaves the outlet free to sit at equilibrium, at a mixing limit, or at exhaustion of a reactant. Fast and complete are different statements.

## Equilibrium as a ceiling

$$
K_c=\prod_i C_i^{\nu_i}
$$

[eq.chem.equilibrium_const] is the concentration equilibrium constant for an ideal constant-density mixture. The powers \(\nu_i\) are signed stoichiometric coefficients, positive for products and negative for reactants, so the product is the usual products-over-reactants ratio. The record lists the unit as 1 because the powers can cancel. When \(\sum \nu_i \neq 0\), \(K_c\) carries concentration units. A \(K_c\) fitted in mol/L is numerically different from one written in mol/m³ by \(1000^{\sum \nu_i}\).

The rate law sets the time to approach that composition. A large forward \(k\) and a small \(K_c\) approach a reactant-rich equilibrium quickly. A large \(K_c\) and a small \(k\) describe a favorable equilibrium that a short reactor never reaches. Both numbers belong in the design file.

A pressure-explicit equilibrium constant is a neighbor of this concentration product: convert with the equation of state when the measured variables are partial pressures or mole fractions. Inserting bar directly into [eq.chem.equilibrium_const] breaks the constant-density concentration form.

## Diffusion inside catalyst particles

Bulk mixing can be excellent while the pellet interior is starved.

$$
\phi=L\sqrt{\frac{k}{D_{\mathrm{eff}}}}
$$

[eq.chem.thiele_modulus] is an isothermal first-order schematic. \(L\) is the pellet length used to define the modulus (slab half-thickness, or often particle volume over external area for other shapes), \(k\) is a first-order constant in s⁻¹, and \(D_{\mathrm{eff}}\) is the effective diffusivity in the porous solid. Large \(\phi\) means reaction is fast relative to diffusion across \(L\): reactant is consumed before it reaches the center.

$$
\eta=\frac{r_{\mathrm{obs}}}{r_{\mathrm{surface}}}
$$

[eq.chem.effectiveness_factor] is the observed rate divided by the rate at surface conditions, with a defined particle average. \(\eta\) near 1 means the pellet interior sees essentially the surface concentration. A small \(\eta\) means observed production is a fraction of the intrinsic surface rate. The isothermal first-order slab has a closed form \(\tanh\phi/\phi\) that is a separate geometry result; this record is only the ratio of rates.

Use \(r_{\mathrm{obs}} = \eta\, r_{\mathrm{surface}}\) inside the reactor volume equation. Applying a second effectiveness factor to catalyst mass counts the same correction twice.

External film resistance is a different step. The effectiveness factor here is an internal ratio at a stated surface concentration. If the bulk concentration is what you measured, the film drop has to be closed before \(C_s\) is known.

## Orders of magnitude

| Quantity | Typical magnitude | Basis |
|---|---|---|
| \(E_a\), many liquid organic reactions | 40–80 kJ/mol | homogeneous kinetics ranges; design uses the measured value |
| \(E_a\), diffusion in ordinary liquids | about 10–20 kJ/mol | tracks viscosity more than a chemical barrier |
| First-order \(k\) in process equipment | \(10^{-4}\) to \(10\ \mathrm{s^{-1}}\) | residence times from hours down to a few seconds |
| \(D_{AB}\) in water, small solutes | about \(10^{-9}\ \mathrm{m^2/s}\) | dilute, near room temperature |
| \(D_{AB}\) in gases | about \(10^{-5}\ \mathrm{m^2/s}\) | binary gases near ambient pressure |
| \(D_{\mathrm{eff}}\) in porous catalyst | \(10^{-10}\) to \(10^{-8}\ \mathrm{m^2/s}\) | tortuosity and pore size cut the bulk diffusivity |
| Packed-bed extrudates | 1–5 mm | common industrial pellet sizes; powders are far smaller |

Use the table to see whether a computed \(\phi\) or Da is surprising. Replace every entry with measured properties before the number enters a vessel specification.

### Units that have to travel with k

The power-law record fixes \(r\) in mol/(m³·s) when concentrations are in mol/m³. Change the concentration variable and the units of \(k\) change with it.

| Rate form | Units of \(k\) if \(r\) is mol/(m³·s) | Numeric check |
|---|---|---|
| \(r = k C_A\) | s⁻¹ | \(k = 1.97\ \mathrm{s^{-1}}\), \(C_A = 100\ \mathrm{mol/m^3}\) gives \(r = 197\) |
| \(r = k C_A^{2}\) | m³/(mol·s) | \(k = 0.01\), \(C_A = 100\) gives \(r = 100\ \mathrm{mol/(m^3\cdot s)}\) |
| \(r = k\) | mol/(m³·s) | zero order; \(k\) is already the rate until the reactant is gone |
| \(r = k C_A C_B\) | m³/(mol·s) | both concentrations have to be in the same unit system as \(k\) |

A constant published as \(2.5\times 10^{-3}\ \mathrm{L/(mol\cdot s)}\) is \(2.5\times 10^{-6}\ \mathrm{m^3/(mol\cdot s)}\). Using the liter value with mol/m³ concentrations overstates a second-order rate by \(10^{3}\). Write the unit on the same line as the number.

## Heat release sitting next to the rate

Once \(r\) is known, the volumetric heat release for a single reaction is \((-\Delta H)\, r\) when \(\Delta H\) is the enthalpy of reaction per mole of the extent that matches \(r\). That product is the source term the energy balance has to remove. It is a neighbor of the rate law: the rate law does not contain \(\Delta H\).

Take the example rate \(197\ \mathrm{mol/(m^3\cdot s)}\) and a heat of reaction of magnitude \(80\ \mathrm{kJ/mol}\), a common organic scale rather than a named chemistry. The volumetric load is \(197 \times 80000 = 1.6\times 10^{7}\ \mathrm{W/m^3}\), about 16 MW per cubic metre of reacting volume. A vessel that can exchange only a few hundred kW per cubic metre through its wall will climb in temperature until the rate, the equilibrium constant, and the cooling rate meet. Large Da and a large \(E_a\) make that meeting point sensitive to a few degrees.

Endothermic reactions flip the sign: the same arithmetic is a refrigeration load. Either way, quote \(r\) and \(\Delta H\) on a consistent extent (per mole of A, or per mole of reaction) so the product is watts per cubic metre.

## Constant-volume batch as a check on k

For one reaction in a closed, constant-density vessel, the species statement is \(\mathrm{d}C_A/\mathrm{d}t = r_A\). With a first-order consumption \(r_A = -k C_A\), integration gives \(C_A = C_{A0} e^{-kt}\). That integral is the power-law record plus a constant-volume balance. It is the right check on a quoted \(k\) before anyone sizes a flow vessel.

Using the \(k = 1.97\ \mathrm{s^{-1}}\) obtained below, a charge at \(C_{A0} = 100\ \mathrm{mol/m^3}\) held for 1.0 s falls to \(100 \times e^{-1.97} = 14\ \mathrm{mol/m^3}\). Conversion on A is 0.86. The same \(k\) for 0.2 s only reaches conversion \(1 - e^{-0.39} = 0.32\). Early samples and final samples have to agree with one \(k\); a good final conversion with a slow start means the first-order form is wrong or the temperature was still rising.

Flow equipment evaluates the rate at a different place. A single stirred tank uses the exit composition for the whole volume. A plug-flow unit integrates \(1/(-r_A)\) from inlet to outlet. Those volume formulas live with the reactor models; the rate you insert is still [eq.chem.rate_law_power] at the local temperature.

## Experiments that separate the models

Run these before treating a laboratory \(k\) as a design constant:

1. Repeat the same composition and temperature. Scatter sets the uncertainty in \(k\), which Arrhenius then amplifies.
2. Change stirrer speed or linear velocity at fixed pellet size. A rate that rises with speed is still in an external film limit.
3. Change pellet diameter at fixed surface velocity. A rate per catalyst mass that changes with diameter is internally diffusion-limited. [eq.chem.thiele_modulus] should move in proportion to \(L\).
4. Plot \(\ln k\) versus \(1/T\) over at least 20–30 K. A straight line supports one \(E_a\). A break means a mechanism change or the onset of diffusion limits.
5. For a suspected strong internal limit on an isothermal first-order pellet, the apparent activation energy falls toward half the intrinsic value. That factor-of-two limit is a standard asymptotic result for this schematic; it is not a separate stored equation. An apparent \(E_a\) of 40 kJ/mol on a chemistry whose intrinsic barrier is near 80 kJ/mol is a reason to crush the pellet and measure again.
6. Close an atom balance on the effluent. A rate fitted to a disappearance of A that does not appear as product is adsorption, a leak, or a second reaction.
7. Vary feed concentration widely enough to see whether \(\alpha\) is constant. Two points do not identify a power law.

## Checkable example

Take a first-order power law \(r = k C_A\) with \(A = 1.0\times 10^{9}\ \mathrm{s^{-1}}\) and \(E_a = 50\ \mathrm{kJ/mol}\). At \(T = 300\ \mathrm{K}\) and \(R = 8.314\ \mathrm{J/(mol\cdot K)}\):

- \(E_a/(RT) = 50000/(8.314\times 300) = 20.05\).
- \(k = 1.0\times 10^{9} \times e^{-20.05} = 1.97\ \mathrm{s^{-1}}\) by [eq.chem.arrhenius].
- At \(C_A = 100\ \mathrm{mol/m^3}\), \(r = 1.97\times 100 = 197\ \mathrm{mol/(m^3\cdot s)}\) by [eq.chem.rate_law_power].
- \(\tau_{\mathrm{rxn}} = 1/k = 0.508\ \mathrm{s}\).

A constant-density vessel with \(V = 0.010\ \mathrm{m^3}\) and \(v_0 = 0.002\ \mathrm{m^3/s}\) has space time \(\tau = V/v_0 = 5.0\ \mathrm{s}\) by [eq.chem.residence_time_pfr]. Then \(\mathrm{Da} = 5.0/0.508 = 9.8\) by [eq.chem.damkohler]. On this inlet-rate scale the reaction is fast relative to the time the fluid spends in the vessel.

The same first-order constant inside an isothermal pellet with \(L = 1\ \mathrm{mm}\) and \(D_{\mathrm{eff}} = 1\times 10^{-9}\ \mathrm{m^2/s}\) gives \(\phi = 0.001\sqrt{1.97/10^{-9}} = 44\) by [eq.chem.thiele_modulus]. That pellet is deeply diffusion-limited. The intrinsic \(k\) belongs in the Thiele modulus. The reactor volume needs \(r_{\mathrm{obs}}\), which is \(\eta\) times the surface rate by [eq.chem.effectiveness_factor].

At 310 K the same Arrhenius parameters give \(k = 3.76\ \mathrm{s^{-1}}\), 1.9 times the 300 K value. A 10 K error in the temperature used with this activation energy is a factor-of-two error in rate.

## When the rate law does not apply

- The fit is from one temperature and the process moved 30 K outside that window. Refit, or measure again. Arrhenius is an extrapolation model with a single barrier.
- Concentration left the fitted window: solvent-free feed, near-complete conversion, or a change from differential to integral operation. Orders can change when the mechanism changes.
- The mixture density is not constant, but \(K_c\) was evaluated as though concentrations were the equilibrium variables. Gas-phase reactions with changing mole count need a pressure-explicit constant and an equation of state.
- Several reactions share species. One rate and one equilibrium constant do not set selectivity.
- The pellet is not isothermal, or the kinetics are not first order. [eq.chem.thiele_modulus] is an isothermal first-order schematic. Non-first-order moduli use a different grouping of \(k\), \(C_s\), and \(D_{\mathrm{eff}}\).
- Bulk-to-surface mass transfer sets \(C_s\) below the bulk concentration. Internal \(\eta\) does not include that film.
- The reaction is fast relative to mixing in a viscous liquid. A kinetic Damköhler number then overstates the rate the vessel can deliver. The relevant comparison becomes mixing time versus reaction time.
- Photochemical, electrochemical, and many enzyme rates follow intensity, potential, or Michaelis–Menten forms. Folding those variables into \(\alpha\) and \(\beta\) hides the variable that actually moves the rate.
- Apparent activation energy dropped after a pellet-size change. That is evidence of internal diffusion, and the laboratory \(k\) is no longer the intrinsic constant.

## Limits and links

Carry units, concentration basis, and the temperature window with every rate constant. Vessel volume and conversion targets are sized in [Chemical reactors intro](topic.html?id=reactors-intro). The signed coefficients inside \(K_c\) come from [Reaction stoichiometry](topic.html?id=reaction-stoichiometry). Holdup and flows around the vessel are [Mass balances](topic.html?id=mass-balances). Heat release belongs in [Process energy balances](topic.html?id=energy-balances-process). The diffusivity inside \(D_{\mathrm{eff}}\) is the pellet-scale cousin of [Fick’s laws of diffusion](topic.html?id=fick-diffusion). Gas concentration from \(p\) and \(T\) uses [Ideal gas](topic.html?id=ideal-gas).
