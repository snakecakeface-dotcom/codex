---
id: effectiveness-ntu
title: Effectiveness–NTU method
domain: Chemical
status: outline
blurb: Predict heat-exchanger duty from capacity rates and conductance without known
  outlet temperatures.
tags:
- HX
methodologies:
- transport-phenomena
requires:
- heat-exchangers-lmtd
- energy-balances-process
equations:
- eq.heat.ntu
- eq.heat.effectiveness
- eq.heat.overall_u
- eq.heat.ntu_effectiveness_counter
citations:
- cite.mechchem-buet-ntu
- cite.mechchem-doe-exchangers
---

# Effectiveness–NTU method

The effectiveness–NTU method rates a heat exchanger when the inlet temperatures, flow rates, and overall conductance are known and the outlets are not. This article answers how to form the two heat-capacity rates, how NTU and the capacity ratio are defined, what effectiveness means thermodynamically, how the counterflow formula uses those groups, and how to recover outlet temperatures from the duty. The log-mean temperature difference needs the outlets before it can return the duty. Effectiveness–NTU runs the problem in the other direction.

Every numerical result below assumes the arrangement whose formula you invoked. Parallel flow, counterflow, crossflow, and shell-and-tube passes do not share one curve.

## Capacity rates and the number of transfer units

$$
\mathrm{NTU}=\frac{UA}{C_{min}},\quad C=\dot{m}c_p,\quad C_r=\frac{C_{min}}{C_{max}}
$$

[eq.heat.ntu] defines three quantities together. \(C = \dot{m} c_p\) is a stream heat-capacity rate in W/K. \(C_{\min}\) and \(C_{\max}\) are the smaller and larger of the two streams. The capacity ratio is \(C_r = C_{\min}/C_{\max}\), so \(0 < C_r \le 1\) for two finite streams. NTU is the overall conductance \(UA\) divided by \(C_{\min}\), dimensionless.

The recorded assumptions are single-phase streams with approximately constant specific heat, one appropriate average \(U\), and both capacity rates on the same basis. Evaluate \(c_p\) at a stated mean temperature for each stream. A 20% error in the smaller \(c_p\) moves \(C_{\min}\), NTU, and \(C_r\) together.

\(UA\) and \(C_{\min}\) have to use consistent energy units. A conductance of \(2.0\ \mathrm{kW/K}\) and a \(C_{\min}\) of \(1.0\ \mathrm{kW/K}\) give \(\mathrm{NTU} = 2\). The same conductance written as 2000 W/K against a \(C_{\min}\) left in kW/K is an invisible factor of 1000.

### Which stream is C_min

Compute both products before choosing. Equal mass flows do not mean equal capacity rates when the specific heats differ. A gas and a liquid in the same exchanger almost always put the gas on \(C_{\min}\) because \(c_p\) per mass is similar while the gas mass flow is smaller, but check the products. The stream with \(C_{\min}\) is the one that can change temperature the most. It is also the stream that appears in the denominator of NTU and in the denominator of effectiveness.

## Effectiveness

$$
\varepsilon=\frac{\dot{Q}}{C_{min}(T_{h,in}-T_{c,in})}
$$

[eq.heat.effectiveness] is the actual duty divided by the thermodynamic maximum for the two inlet temperatures. The maximum is \(C_{\min}(T_{h,\mathrm{in}} - T_{c,\mathrm{in}})\): an infinitely large counterflow exchanger can bring the \(C_{\min}\) stream all the way to the other inlet temperature, and energy balance then fixes the other outlet. The recorded assumptions are a steady exchanger without external heat loss and single-phase streams with well-defined capacity rates.

Effectiveness lies between 0 and 1 when the signs and the capacity rates are consistent. A calculated value above 1 means the duty, the inlet difference, or the identity of \(C_{\min}\) is inconsistent. It is not a physical exchanger.

The definition itself does not know whether the unit is counterflow or parallel. The arrangement enters only when you relate \(\varepsilon\) to NTU and \(C_r\).

## Overall coefficient on one area

NTU needs \(UA\), and \(U\) is only defined together with the area it multiplies. For a plane wall with the same area on every term,

$$
\frac{1}{U}=\frac{1}{h_i}+R''+\frac{1}{h_o}
$$

[eq.heat.overall_u] puts the two film coefficients and a combined wall-plus-fouling resistance \(R''\) on one area basis. The assumption is that each term uses that same area. A tube with different inner and outer areas has to be referred to one chosen surface before the terms are added; the plane formula does not do that radius correction.

Example on a common area: \(h_i = 2000\ \mathrm{W/(m^2\cdot K)}\), \(h_o = 800\ \mathrm{W/(m^2\cdot K)}\), wall \(L = 2\ \mathrm{mm}\), \(k = 15\ \mathrm{W/(m\cdot K)}\) so \(L/k = 1.3\times 10^{-4}\ \mathrm{m^2\cdot K/W}\), plus fouling \(R''_{\mathrm{foul}} = 2\times 10^{-4}\ \mathrm{m^2\cdot K/W}\).

- \(1/h_i = 5.0\times 10^{-4}\)
- \(L/k = 1.3\times 10^{-4}\)
- fouling \(= 2.0\times 10^{-4}\)
- \(1/h_o = 1.25\times 10^{-3}\)
- \(1/U = 2.08\times 10^{-3}\), so \(U = 480\ \mathrm{W/(m^2\cdot K)}\)

The cold-side or gas-side film is more than half of \(1/U\). Adding metal thickness changes \(U\) in the second digit. Adding another \(2\times 10^{-4}\) of fouling does not. If \(A = 20\ \mathrm{m^2}\) on this same basis, \(UA = 9600\ \mathrm{W/K}\). Against \(C_{\min} = 4000\ \mathrm{W/K}\), \(\mathrm{NTU} = 2.4\).

## Counterflow formula

For counterflow with \(C_r \neq 1\),

$$
\varepsilon=\frac{1-\exp[-NTU(1-C_r)]}{1-C_r\exp[-NTU(1-C_r)]}
$$

[eq.heat.ntu_effectiveness_counter] is that expression. The assumptions on the record are counterflow and the \(C_r \neq 1\) form. Parallel flow, crossflow, and multipass shells use different formulas. Substituting a shell-side NTU into this expression rates a counterflow unit you do not have.

As \(C_r\) approaches 1 the expression becomes \(0/0\). The counterflow limit at equal capacity rates is \(\varepsilon = \mathrm{NTU}/(1+\mathrm{NTU})\). That limit is the analytical continuation of this relation; it is not a second stored equation, and it is still counterflow only. At \(\mathrm{NTU} = 2\) and \(C_r = 1\), \(\varepsilon = 2/3 \approx 0.667\). The \(C_r = 0.5\) result below is higher, which is the expected direction: unbalanced counterflow can push the weak stream closer to the other inlet.

At \(C_r \to 0\) (one stream isothermal, the usual idealization of a pure condenser or boiler paired with a sensible stream), every common arrangement collapses toward \(\varepsilon = 1 - \exp(-\mathrm{NTU})\). At \(\mathrm{NTU} = 2\), that is \(0.865\). Use it only when one capacity rate is genuinely much larger, or when a phase change holds the temperature. The stored NTU definition used \(C = \dot{m} c_p\), which does not describe a latent-only stream. Treat \(C_r \to 0\) as the neighboring limit and compute the phase-change duty from the latent heat and the mass flow.

| Arrangement | What fixes \(\varepsilon(\mathrm{NTU}, C_r)\) | Practical note |
|---|---|---|
| Counterflow | the formula above for \(C_r \neq 1\) | highest \(\varepsilon\) of the single-pass arrangements at the same NTU and \(C_r\) |
| Parallel flow | a different closed form | outlets cannot cross; \(\varepsilon\) stays below \(1/(1+C_r)\) |
| Crossflow, unmixed / mixed | still another pair of formulas | depends on which stream is mixed |
| Shell-and-tube, multipass | charts or series solutions in NTU and \(C_r\) | a correction-factor LMTD rating is the same physics |
| \(C_r \to 0\) | \(1-e^{-\mathrm{NTU}}\) for the usual arrangements | phase change or a very large liquid stream |

The DOE exchanger discussion notes that counterflow transfers more heat than parallel flow under comparable terminal conditions. The table is why: at fixed NTU and \(C_r\), the counterflow effectiveness is higher, so the duty \( \varepsilon C_{\min}(T_{h,\mathrm{in}}-T_{c,\mathrm{in}}) \) is higher.

## A gas stream against a liquid stream

Capacity rate is \(\dot{m} c_p\), not the fluid that “looks bigger.” Take a counterflow heater with hot liquid \(\dot{m}_h = 2.0\ \mathrm{kg/s}\), \(c_{p,h} = 4180\ \mathrm{J/(kg\cdot K)}\), so \(C_h = 8360\ \mathrm{W/K}\), and cold gas \(\dot{m}_c = 1.0\ \mathrm{kg/s}\), \(c_{p,c} = 1000\ \mathrm{J/(kg\cdot K)}\), so \(C_c = 1000\ \mathrm{W/K}\). Then \(C_{\min}\) is the gas and \(C_r = 1000/8360 = 0.120\).

With \(UA = 2000\ \mathrm{W/K}\), \(\mathrm{NTU} = 2000/1000 = 2.0\). The counterflow expression gives \(\varepsilon = 0.845\). For inlet temperatures 100°C and 20°C, \(Q = 0.845\times 1000\times 80 = 67.6\ \mathrm{kW}\). The gas rises \(67.6\ \mathrm{K}\) to about \(88^\circ\mathrm{C}\). The liquid drops \(67.6/8.36 = 8.1\ \mathrm{K}\) to about \(92^\circ\mathrm{C}\).

Using \(C_{\max}\) in the NTU denominator by mistake produces \(\mathrm{NTU} = 2000/8360 = 0.24\) and a duty that has no relation to this exchanger. The smaller capacity rate is the one in [eq.heat.ntu] and in [eq.heat.effectiveness].

If fouling later cuts \(U\) by 20%, NTU falls from 2.0 to 1.6 at the same flows. Counterflow at \(C_r = 0.5\) would move from \(\varepsilon = 0.775\) to \(\varepsilon = 0.710\), and the 80 kW ceiling example would move from 62.0 kW to 56.8 kW. A 20% loss of \(U\) is an 8% loss of duty here because effectiveness flattens as NTU grows. At NTU near 0.5 the same percentage loss of \(U\) shows up almost one-for-one in the duty.

Parallel flow at \(\mathrm{NTU} = 2\), \(C_r = 0.5\) has \(\varepsilon = (1-\exp[-NTU(1+C_r)])/(1+C_r) = 0.633\), so \(Q = 50.7\ \mathrm{kW}\) on the 80 kW ceiling. That parallel-flow expression is the standard single-pass partner of the stored counterflow formula. It is not [eq.heat.ntu_effectiveness_counter]. Using the counterflow number for a parallel-flow coil overstates this case by \(62.0/50.7 - 1 \approx 22\%\).

## Orders of magnitude

| Service | NTU you often see | Basis |
|---|---|---|
| Gas–gas, plain tubular | about 0.5–2 | low \(h\) on both sides, so \(UA\) struggles to exceed \(C_{\min}\) |
| Liquid–liquid process exchanger | about 1–5 | film coefficients of hundreds to thousands of W/(m²·K) |
| Sensible stream against a boiling or condensing stream | often sized for \(\varepsilon > 0.8\) | \(C_r\) small; NTU near 2 already gives \(\varepsilon \approx 0.86\) in the \(C_r \to 0\) limit |
| Compact gas heat exchanger or regenerator | 5–20 and higher | large area density; check pressure drop before celebrating NTU |

An NTU of 0.3 on a gas heater is a short coil: effectiveness will be modest in every arrangement. An NTU of 10 in counterflow at \(C_r = 1\) gives \(\varepsilon = 10/11 \approx 0.91\). Pushing from 0.91 to 0.98 costs a large added area because \(\varepsilon = \mathrm{NTU}/(1+\mathrm{NTU})\) flattens. That diminishing return is the reason a specification of \(\varepsilon = 0.99\) at \(C_r\) near 1 is an area and pressure-drop decision, not a small extension of an NTU = 3 unit.

## Checkable example

**Definition check, any arrangement.** Hot inlet \(100^\circ\mathrm{C}\), cold inlet \(20^\circ\mathrm{C}\), \(C_{\min} = 1.0\ \mathrm{kW/K}\). A model that applies to the actual arrangement gives \(\varepsilon = 0.60\).

- Maximum duty: \(1.0\times (100-20) = 80\ \mathrm{kW}\).
- Actual duty: \(0.60\times 80 = 48\ \mathrm{kW}\) by [eq.heat.effectiveness].
- If \(C_h = 2.0\ \mathrm{kW/K}\), the hot stream drops \(48/2.0 = 24\ \mathrm{K}\), so \(T_{h,\mathrm{out}} = 76^\circ\mathrm{C}\).
- If \(C_c = C_{\min} = 1.0\ \mathrm{kW/K}\), the cold stream rises \(48/1.0 = 48\ \mathrm{K}\), so \(T_{c,\mathrm{out}} = 68^\circ\mathrm{C}\).

Those outlets are inside the inlet span. They still have to be reachable in the chosen arrangement. In parallel flow the cold outlet cannot pass the hot outlet; here \(68^\circ\mathrm{C} < 76^\circ\mathrm{C}\), so this particular pair does not violate that parallel-flow limit. A different capacity pair might.

**Counterflow formula check.** \(\mathrm{NTU} = 2\), \(C_r = 0.5\).

- \(\mathrm{NTU}(1-C_r) = 1\).
- \(e^{-1} = 0.3679\).
- \(\varepsilon = (1-0.3679)/(1-0.5\times 0.3679) = 0.6321/0.8161 = 0.775\) by [eq.heat.ntu_effectiveness_counter].
- With the same inlets and \(C_{\min} = 1.0\ \mathrm{kW/K}\), \(Q_{\max} = 80\ \mathrm{kW}\) and \(Q = 0.775\times 80 = 62.0\ \mathrm{kW}\).

If this counterflow unit is the one with \(C_c = 1.0\ \mathrm{kW/K}\) and \(C_h = 2.0\ \mathrm{kW/K}\), then \(C_r = 0.5\) matches, the cold stream rises 62 K to \(82^\circ\mathrm{C}\), and the hot stream drops 31 K to \(69^\circ\mathrm{C}\). The cold outlet lies above the hot outlet. Counterflow allows that temperature cross; parallel flow at these inlets would not. The 62 kW figure is a counterflow result. It is not the duty of a 1-2 shell-and-tube exchanger with the same NTU.

## Recovering outlets and closing the balance

After \(\varepsilon\) is known:

1. \(Q = \varepsilon\, C_{\min}(T_{h,\mathrm{in}} - T_{c,\mathrm{in}})\).
2. \(T_{h,\mathrm{out}} = T_{h,\mathrm{in}} - Q/C_h\).
3. \(T_{c,\mathrm{out}} = T_{c,\mathrm{in}} + Q/C_c\).
4. Confirm \(Q\) computed from the hot stream equals \(Q\) computed from the cold stream. External loss breaks that equality on purpose; the effectiveness definition used here assumed it was negligible.
5. Compare each outlet with the thermodynamic ceiling: the \(C_{\min}\) stream cannot pass the other inlet, and a parallel-flow pair cannot cross.

If the outlets were known in advance and the area was the unknown, the LMTD method is the direct route. Effectiveness–NTU and LMTD agree when both are applied to the same arrangement, the same \(U\), and constant capacity rates. A mismatch is an arithmetic or an arrangement error, not a physical difference.

## When ε–NTU does not apply

- Specific heat varies strongly between inlet and outlet (supercritical fluids, a wide temperature range on a gas with changing \(c_p\)). Split the exchanger into zones with local \(C\) and local \(U\), or integrate the energy balance.
- One stream is evaporating or condensing through a temperature glide, or through a desuperheat–condense–subcool path. One NTU and one \(C\) do not describe three zones. The \(C_r \to 0\) limit covers only the isothermal phase-change idealization.
- \(U\) changes sharply along the length because viscosity, fouling, or regime changes. The single average \(U\) in [eq.heat.ntu] is then a modeling choice you should test by zoning.
- External heat loss is a design feature (an uninsulated line) or a problem. The effectiveness definition used \(Q\) as the stream-to-stream duty in a unit without external loss.
- Flow is maldistributed. The NTU you compute from nominal \(UA\) and nominal \(C_{\min}\) overstates the effectiveness of a header that starves part of the core.
- The arrangement formula does not match the hardware. A counterflow \(\varepsilon\) used to sell a parallel-flow or 1-shell-pass unit will not be measured on the test stand.
- \(C_r = 1\) was substituted into the \(C_r \neq 1\) counterflow expression. Use the equal-capacity limit instead of a numerical \(0/0\).
- Radiation or a process heat release inside one channel adds a source the two-stream effectiveness definition does not carry.

## Limits and links

Quote NTU, \(C_r\), the arrangement formula, and the area basis of \(U\) with the duty. When the four terminal temperatures are already known, size or rate the unit with [Heat exchangers — LMTD](topic.html?id=heat-exchangers-lmtd). The stream enthalpy changes that must match \(Q\) are [Process energy balances](topic.html?id=energy-balances-process). Film coefficients that enter \(h_i\) and \(h_o\) come from [Introduction to convection](topic.html?id=convection-intro) and [Nusselt-number correlations](topic.html?id=nusselt-correlations). Wall and fouling resistances in series with those films are [Thermal resistance networks](topic.html?id=thermal-resistance).
