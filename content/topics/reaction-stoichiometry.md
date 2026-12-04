---
id: reaction-stoichiometry
title: Reaction stoichiometry
domain: Chemical
status: outline
blurb: Use balanced reaction coefficients to calculate limiting reactants, theoretical
  amounts, and yield.
tags:
- reactions
- limiting-reactant
methodologies:
- conservation-laws
requires:
- mass-balances
equations:
- eq.chem.reaction_extent
- eq.chem.percent_yield
- eq.chem.stoich_extent
- eq.chem.limiting_reagent
- eq.chem.stoich_mass
citations:
- cite.chem-stoichiometry-openstax
- cite.chem-reaction-yields-openstax
---

# Reaction stoichiometry

Reaction stoichiometry converts a balanced chemical equation into quantitative mole relationships. The coefficients describe the relative amounts consumed and formed, not the reaction rate or the fraction that will react in practice. Balance atoms and charge first; only then use the coefficients for material calculations. OpenStax covers reaction ratios, limiting reactants, and yields in its introductions to [reaction stoichiometry](https://openstax.org/books/chemistry-atoms-first-2e/pages/7-3-reaction-stoichiometry) and [reaction yields](https://openstax.org/books/chemistry-atoms-first-2e/pages/7-4-reaction-yields).

## Reaction extent and limiting reactant

For one balanced reaction, the signed coefficient and reaction extent determine each species amount through `eq.chem.reaction_extent`. Reactants have negative coefficients; products have positive coefficients. For a reactant with initial amount \(n_{i,0}\), the largest possible extent is limited by the smallest available amount divided by the absolute reactant coefficient.

Consider \(2\,\mathrm{H_2}+\mathrm{O_2}\rightarrow2\,\mathrm{H_2O}\), starting with 5 mol of hydrogen and 2 mol of oxygen. Hydrogen permits an extent of \(5/2=2.5\) mol, while oxygen permits \(2/1=2\) mol, so oxygen is limiting. At complete consumption of the limiting reactant, 4 mol of water form and 1 mol of hydrogen remains. Check the atom balance: the consumed 4 mol of hydrogen molecules and 2 mol of oxygen molecules supply the same hydrogen and oxygen atom counts as the 4 mol of water produced.

## Theoretical and actual yield

The theoretical product amount follows from the balanced equation and limiting reactant. The isolated amount can be lower because of incomplete conversion, competing reactions, transfer losses, or separation limits. Compare actual and theoretical amounts on the same mass or molar basis with `eq.chem.percent_yield`; for example, 3.6 mol isolated against 4.0 mol theoretical is a 90% yield.

Keep yield distinct from conversion and selectivity. Conversion measures how much of a chosen reactant was consumed; selectivity compares formation of a desired product against competing products; yield combines reactant use and product formation relative to a chosen basis. A high yield calculation does not establish a fast, safe, or economically viable process.

## Assumptions and next steps

These calculations assume a correctly balanced reaction and known feed composition. Impure feeds, multiple reactions, recycle, equilibrium limits, and phase changes require additional balances or models. For several simultaneous reactions, assign a separate extent to each independent reaction and check that the resulting species amounts remain physically possible. Continue to [mass balances](topic.html?id=mass-balances) for system-level accounting and [process energy balances](topic.html?id=energy-balances-process) for heat and work.
