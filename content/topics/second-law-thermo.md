---
id: second-law-thermo
title: Second law & entropy
domain: Mechanical
status: outline
blurb: Evaluate process direction, entropy generation, and limits on work conversion.
tags:
- thermo
methodologies:
- conservation-laws
- thermodynamic-cycles
requires:
- first-law-thermo
equations:
- eq.thermo.entropy_balance
- eq.energy.carnot
- eq.thermo.entropy_balance_idea
- eq.energy.exergy_heat
- eq.energy.carnot_cop_heat
citations:
- cite.mechchem-nasa-entropy
---

# Second law & entropy

The first law accounts for energy but cannot distinguish a feasible process from an impossible one. The second law introduces entropy and constrains process direction: for an isolated system, total entropy cannot decrease. Entropy is a state property, while entropy generation measures irreversibility within a process. Friction, mixing, finite-temperature heat transfer, and unrestrained expansion generate entropy.

For a control volume, entropy changes through heat transfer at boundary temperatures and through mass streams; internal irreversibility appears as nonnegative entropy generation. The accounting relation is [eq.thermo.entropy_balance]. Heat transfer into a system is positive in that record's convention, so heat rejected contributes negatively. Entropy generation cannot be assigned a negative value to “make the balance work.”

## Example

Transfer 100 kJ of heat from a 400 K reservoir to a 300 K reservoir. The hot reservoir's entropy change is −100/400 = −0.25 kJ/K and the cold reservoir's change is +100/300 ≈ +0.333 kJ/K. The total change is about +0.083 kJ/K, consistent with a spontaneous heat transfer from hot to cold. Reversing that direction without work input would require a refrigerator and an additional work interaction.

## Reversible limits and use

Reversible processes are ideal limits with zero entropy generation; they can benchmark achievable work or minimum work input. A heat engine cannot convert all heat from a single reservoir into work in a cycle, and a refrigerator requires work to move heat from cold to hot. Entropy balances help check component models and cycle calculations, but property values must come from a suitable equation of state or tables. For the Rankine cycle, compare ideal isentropic components with real entropy generation; see [first law](topic.html?id=first-law-thermo) for energy bookkeeping and [steam tables](topic.html?id=steam-tables) for water/steam properties.


The maximum efficiency of an ideal heat engine depends on the temperatures of its hot and cold reservoirs, not on the working fluid's identity. Real engines fall below that reversible bound because of finite temperature differences, friction, mixing, and other entropy-generating processes. This makes entropy a practical diagnostic rather than merely an abstract state property.
